#!/usr/bin/env python3
"""Check the search record of a question before the question reaches a person.

    question_gate.py check RECORD.json [--transcript SESSION.jsonl] [--sources MAP.json]
    question_gate.py sample [--share 0.1] [--dir PROJECT]
    question_gate.py --hook < payload.json         the PreToolUse hook on AskUserQuestion
    question_gate.py --hook-stop < payload.json    the hook on Stop and SubagentStop

The project directory is $CLAUDE_PROJECT_DIR when it is set and not empty; otherwise it is the
payload's cwd in the hook modes, --dir or the working directory for sample, and the working
directory for check. A relative source of a record resolves against it. The gate's files stand
under <project>/.claude/checking-before-asking/: records/*.json, sources.json, gate-log.jsonl
and the state of the stop hook in stop/.

The record is one JSON object: question, kind (fact, intent, consent, action, conflict,
obligation), changes, searches (a list of {source, looked_for, result, quote?, reason?}, result
one of "quote", "not found", "could not read", "not searched"), answerer ({verdict, quote?,
source?}), why_person, asked_before (a boolean, optional). The source map is
{"sources": [{"name": ..., "path": ...?, "holds": ...}]}.

check runs four checks and prints one problem per line, "<CODE>: <where>: <what>":
  FORM, SETTLED  the form the kind requires; a fact whose answerer found the answer is SETTLED
  QUOTE          every quoted passage stands in the file its entry names, white space collapsed;
                 a quote whose source is neither an existing path nor an address is a problem,
                 and a quote from an address is not checked
  TRANSCRIPT     with --transcript: a reading call of the session names every source searched
                 (results quote, not found, could not read). A local source is read by Read,
                 Grep, Glob, NotebookRead, LS or Bash; an address by WebFetch or Bash. A call
                 names a local source by the source as written, its absolute or real path, or its
                 last two path parts. A Grep or Glob call whose path scope is a directory above
                 the source, or the project directory when the call gives none, names it only
                 when its pattern holds a word of the entry's looked_for (three or more letters
                 or digits in any script, case ignored). A Bash call that names
                 checking-before-asking/records confirms nothing, and neither does a call in the
                 journal of the question-answerer agent. A source that is neither an existing
                 path nor an address is not checked.
  ANSWERER       with --transcript, for a fact: a dispatch of the question-answerer agent whose
                 prompt repeats the record's question, and the reply of the latest such dispatch:
                 its answer to the question gives the verdict not in the sources or for the
                 person. A verdict answered is SETTLED. A missing agent journal skips the reply
                 check with one notice on stderr.
  MAP            with --sources, for a fact: a search covers every source of the map
Exit: 0 the record holds; 1 problems; 2 an unreadable record, transcript or map.

The transcript is the session's journals: given P, the session directory is P without its
suffix, or P/../.. when P lies in a directory named subagents, whose main journal is that
directory's path with .jsonl added. The journals read are the main journal, P, the hook's
agent_transcript_path and every subagents/*.jsonl; a journal other than P that cannot be read is
skipped.

sample prints, one JSON line each, a random share of the distinct questions the gate held, at
least one when the log holds any. Exit: 0; 2 an unreadable log or a share outside (0, 1].

--hook finds, for each question of the card, the newest record whose question stands in the
question text (white space collapsed, case ignored) and checks it with the payload's transcript
and the project's sources.json. A card whose every question has a record that holds passes with
exit 0. Otherwise the problems of each held question go to stderr, then the hold text: the
repair of each problem code present, with exit 2. A record with "asked_before": true whose
question the log shows held before passes as asked twice. In plan mode the card passes with one
notice. Each run appends one line to the log for each question of the card: time, session,
agent (inside a sub-agent), question, kind, outcome (held, passed, passed-asked-twice,
passed-plan-mode, and waited for a question not held on a held card) and problems. A failure of
the gate itself lets the card pass: exit 0 with one line on stderr.

With CHECKING_BEFORE_ASKING_GATE set to 0 both hooks let everything pass and write no log line.
--hook-stop acts only when CHECKING_BEFORE_ASKING_STOP is 1. When the last assistant message
ends in a question that no record's question stands in, it prints
{"decision": "block", "reason": STOP_GUIDANCE} once per session and message. It always exits 0.

Standard library only; run as python3 -I. Writes only the log and stop/; no network.
"""
from __future__ import annotations

import argparse
import enum
import hashlib
import json
import math
import os
import random
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path
from typing import Iterator, Mapping

KINDS = ("fact", "intent", "consent", "action", "conflict", "obligation")
# The kinds only the person can answer; each record of them says why in why_person.
PERSON_KINDS = ("intent", "consent", "action", "obligation")
QUOTE, NOT_FOUND, COULD_NOT_READ, NOT_SEARCHED = "quote", "not found", "could not read", "not searched"
RESULTS = (QUOTE, NOT_FOUND, COULD_NOT_READ, NOT_SEARCHED)
NOT_IN_THE_SOURCES = "not in the sources"
ANSWERER_AGENT = "question-answerer"
DISPATCH_TOOLS = ("Agent", "Task")
READING_TOOLS = ("Read", "Grep", "Glob", "NotebookRead", "LS", "Bash")
ADDRESS_TOOLS = ("WebFetch", "Bash")
SCOPED_TOOLS = ("Grep", "Glob")
# The verdicts of the question-answerer agent that leave the question to the person.
OPEN_VERDICTS = (NOT_IN_THE_SOURCES, "for the person")

STATE = Path(".claude") / "checking-before-asking"
RECORDS = STATE / "records"
LOG = STATE / "gate-log.jsonl"
SOURCES = STATE / "sources.json"
STOP = STATE / "stop"
STOP_SWITCH = "CHECKING_BEFORE_ASKING_STOP"
GATE_SWITCH = "CHECKING_BEFORE_ASKING_GATE"
GATE_OFF = "0"
# A Bash call whose command holds this writes or checks a record, so it confirms no source.
RECORDS_MARK = "/".join(RECORDS.parts[-2:])

URL = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*://")
WHITE_SPACE = re.compile(r"\s+")
WORD = re.compile(r"[^\W_]{3,}")
# The closers a question in bold, in quotes or in code ends with; check_question.py cuts the same set.
TAIL = re.compile(r"[\s*)»\"'\]_`]+$")
SESSION_UNSAFE = re.compile(r"[^A-Za-z0-9._-]")
# A journal line is decoded only when it holds a tool_use part, or the result of an answerer dispatch.
TOOL_USE_LINE = re.compile(rb'"type"\s*:\s*"tool_use"')
# An agent id builds a file name, so it holds no path separator and no dot.
AGENT_ID = re.compile(r"[A-Za-z0-9_-]+")
AGENT_JOURNAL = re.compile(r"agent-([A-Za-z0-9_-]+)\.jsonl")

NO_DISPATCH = (f"ANSWERER: answerer: no dispatch of the {ANSWERER_AGENT} agent carries this question; "
               "its dispatch message repeats each question word for word")
NOT_REPLIED = f"ANSWERER: answerer: the {ANSWERER_AGENT} agent has not replied yet; wait for its reply"

HOLD_OPENING = ("The question gate held this card. First try to settle the question yourself: the skill "
                "checking-before-asking gives the steps.")
NO_RECORD_REPAIR = (
    "No record: write the search record, one JSON file in .claude/checking-before-asking/records/ of the "
    "project: {\"question\": the question sentence of the card word for word, \"kind\": fact | intent | "
    "consent | action | conflict | obligation, \"changes\": what each answer changes, \"searches\": "
    "[{\"source\", \"looked_for\", \"result\": quote | not found | could not read | not searched, \"quote\" "
    "or \"reason\"}], and for a fact \"answerer\": {\"verdict\": \"not in the sources\"} after the "
    "question-answerer agent has tried; for the other kinds \"why_person\": why the person alone can "
    "answer}."
)
# The repair of each problem code, in the order the hold text gives them.
REPAIRS = (
    ("FORM", "FORM: repair the field the line names. The skill checking-before-asking, section The gate, "
             "gives the form of a search record."),
    ("QUOTE", "QUOTE: copy the passage from the file character for character, and name the file that "
              "holds it."),
    ("TRANSCRIPT", "TRANSCRIPT: read or search the source with Read, Grep, Glob or a shell command that "
                   "names it by the path the search record gives, then send the same card again. A call "
                   "made a moment ago may be missing from the journal: after such a call, send the same "
                   "card again."),
    ("ANSWERER", "ANSWERER: dispatch the question-answerer agent with the question word for word and the "
                 "sources, wait for its reply, and write its verdict into the search record."),
    ("SETTLED", "SETTLED: use the quoted answer and do not ask."),
    ("MAP", "MAP: search the source the line names, or add it to the search record as \"not searched\" "
            "with its reason."),
)
HOLD_CLOSING = ("When the reason of a hold does not answer the question, set \"asked_before\": true in the "
                "search record and send the same card again: it then passes.")
STOP_GUIDANCE = (
    "Your message ends in a question that has no search record. Before the question reaches the "
    "person, sort it, search the sources and write its record in "
    ".claude/checking-before-asking/records/ of the project, or settle or decide it and end with the "
    "result. This reminder comes once for this message."
)


class Unreadable(Exception):
    """An input file that cannot be opened or does not have the shape it needs."""


class Outcome(str, enum.Enum):
    HELD = "held"
    PASSED = "passed"
    PASSED_ASKED_TWICE = "passed-asked-twice"
    PASSED_PLAN_MODE = "passed-plan-mode"
    WAITED = "waited"  # a question not held on a card that another question holds


@dataclass(frozen=True)
class Call:
    """One tool_use part of a journal; time is the timestamp of its line, "" when the line has none."""
    name: str | None
    input: object
    id: str | None = None
    time: str = ""
    agent: str | None = None  # the agent id of the sub-agent journal the call lies in; None elsewhere


@dataclass(frozen=True)
class DispatchResult:
    """The tool_result of an answerer dispatch: every string of its content, and toolUseResult.agentId of its line."""
    texts: tuple[str, ...]
    agent_id: str | None


@dataclass
class Transcript:
    """The tool calls of the session's journals in reading order, and the result of each answerer dispatch by its id."""
    calls: list[Call]
    results: dict[str, DispatchResult]
    subagents: Path | None = None  # <session directory>/subagents; None when unknown
    answerer_agents: set[str] = field(default_factory=set)  # the agent ids the meta files name as question-answerer

    def search_calls(self) -> list[Call]:
        """The calls that can confirm a search: those outside the journals of the question-answerer agent."""
        answerers = self.answerer_agents | {result.agent_id for result in self.results.values() if result.agent_id}
        return [call for call in self.calls if call.agent not in answerers]


def collapse(text: str) -> str:
    return WHITE_SPACE.sub(" ", text).strip()


def normalize(text: str) -> str:
    return collapse(text).casefold()


def is_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def local_path(source: object, project: Path) -> Path | None:
    """The existing file or directory a source names, absolute or under the project; None for a URL or a missing path."""
    if not is_text(source) or URL.match(source):
        return None
    path = Path(source)
    if not path.is_absolute():
        path = project / path
    try:
        return path if path.exists() else None
    except OSError:
        return None


def search_entries(record: dict) -> list[tuple[int, dict]]:
    searches = record.get("searches")
    if not isinstance(searches, list):
        return []
    return [(i, entry) for i, entry in enumerate(searches) if isinstance(entry, dict)]


def form_problems(record: dict) -> list[str]:
    out: list[str] = []
    for field in ("question", "changes"):
        if not is_text(record.get(field)):
            out.append(f"FORM: {field}: a non-empty string is required")
    kind = record.get("kind")
    if kind not in KINDS:
        out.append(f"FORM: kind: {kind!r} is not one of {', '.join(KINDS)}")
    if "searches" in record and not (isinstance(record["searches"], list) and all(isinstance(e, dict) for e in record["searches"])):
        out.append("FORM: searches: a list of objects is required")
    if "asked_before" in record and not isinstance(record["asked_before"], bool):
        out.append("FORM: asked_before: true or false is required")
    entries = search_entries(record)
    for i, entry in entries:
        where = f"searches[{i}]"
        result = entry.get("result")
        if not is_text(entry.get("source")):
            out.append(f"FORM: {where}: source is empty")
        if result not in RESULTS:
            out.append(f"FORM: {where}: result {result!r} is not one of {', '.join(RESULTS)}")
        if result != NOT_SEARCHED and not is_text(entry.get("looked_for")):
            out.append(f"FORM: {where}: looked_for is empty")
        if result == QUOTE and not is_text(entry.get("quote")):
            out.append(f"FORM: {where}: a \"quote\" result carries the passage in quote")
        if result in (COULD_NOT_READ, NOT_SEARCHED) and not is_text(entry.get("reason")):
            out.append(f"FORM: {where}: a {result!r} result carries its reason")
    if kind in PERSON_KINDS and not is_text(record.get("why_person")):
        out.append(f"FORM: why_person: {kind!r} needs one sentence on why the person alone can answer")
    if kind == "intent" and not entries:
        out.append("FORM: searches: an intent carries the search of the earlier answers")
    if kind == "fact":
        out.extend(fact_problems(record, entries))
    if kind == "conflict":
        sources = {entry.get("source") for _, entry in entries if entry.get("result") == QUOTE and is_text(entry.get("source"))}
        if len(sources) < 2:
            out.append("FORM: searches: a conflict needs two \"quote\" entries from two different sources")
    return out


def fact_problems(record: dict, entries: list[tuple[int, dict]]) -> list[str]:
    out: list[str] = []
    if not entries:
        out.append("FORM: searches: a fact needs at least one search")
    elif all(entry.get("result") in (COULD_NOT_READ, NOT_SEARCHED) for _, entry in entries):
        out.append("FORM: searches: nothing was searched")
    answerer = record.get("answerer")
    verdict = answerer.get("verdict") if isinstance(answerer, dict) else None
    if verdict == "answered":
        out.append(f"SETTLED: answerer: the question is settled by «{answerer.get('quote')}» in {answerer.get('source')}; "
                   "use that answer and do not ask")
    elif verdict not in OPEN_VERDICTS:
        out.append(f"FORM: answerer.verdict: {verdict!r}; a fact needs the verdict {NOT_IN_THE_SOURCES!r} or {OPEN_VERDICTS[1]!r} of the question-answerer agent")
    return out


def quote_problems(record: dict, project: Path) -> list[str]:
    out: list[str] = []
    for i, entry in search_entries(record):
        source = entry.get("source")
        if entry.get("result") != QUOTE or not is_text(entry.get("quote")) or not is_text(source) or URL.match(source):
            continue
        path = local_path(source, project)
        if path is None:
            out.append(f"QUOTE: searches[{i}]: {source} is no file that exists; a quoted passage names the file that holds it")
            continue
        if path.is_dir():
            out.append(f"QUOTE: searches[{i}]: {source} is a directory; name the file that holds the passage")
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            out.append(f"QUOTE: searches[{i}]: cannot read {source}: {e}")
            continue
        if collapse(entry["quote"]) not in collapse(text):
            out.append(f"QUOTE: searches[{i}]: the passage does not stand in {source}")
    return out


def strings(value: object) -> Iterator[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


def is_reading_call(call: Call, address: bool) -> bool:
    """Whether the call reads a source: an address when address is true, a local path otherwise."""
    if call.name not in (ADDRESS_TOOLS if address else READING_TOOLS):
        return False
    command = call.input.get("command") if isinstance(call.input, dict) else None
    return not (call.name == "Bash" and isinstance(command, str) and RECORDS_MARK in command)


def source_forms(source: str, path: Path) -> set[str]:
    """The strings by which a call input names the existing path of a source."""
    absolute = os.path.normpath(os.path.abspath(path))
    forms = {source.rstrip("/"), absolute, os.path.realpath(absolute)}
    parts = Path(absolute).parts[1:]
    if len(parts) >= 2:
        # A shell read through a variable, $P/docs/export.md, keeps the last two parts as written.
        forms.add("/".join(parts[-2:]))
    forms.discard("")
    return forms


def transcript_problems(record: dict, project: Path, calls: list[Call]) -> list[str]:
    out: list[str] = []
    # Every string of an input, not its JSON text: JSON escapes backslashes and non-ASCII characters of a path.
    local = ["\n".join(strings(call.input)) for call in calls if is_reading_call(call, False)]
    remote = ["\n".join(strings(call.input)) for call in calls if is_reading_call(call, True)]
    scopes: list[tuple[Path, set[str]]] | None = None
    for i, entry in search_entries(record):
        source = entry.get("source")
        if entry.get("result") not in (QUOTE, NOT_FOUND, COULD_NOT_READ) or not is_text(source):
            continue
        if URL.match(source):
            if not any(source in text for text in remote):
                out.append(f"TRANSCRIPT: searches[{i}]: no WebFetch or Bash call of the session names {source}")
            continue
        path = local_path(source, project)
        if path is None:
            continue
        forms = source_forms(source, path)
        if any(form in text for text in local for form in forms):
            continue
        looked_for = words(entry.get("looked_for"))
        if looked_for and scopes is None:
            scopes = [(search_scope(call, project).resolve(), words(call.input.get("pattern")))
                      for call in calls if call.name in SCOPED_TOOLS and is_reading_call(call, False)
                      and isinstance(call.input, dict)]
        # A search whose scope only holds the source confirms it when it looked for what the entry names.
        if not any(looked_for & pattern and lies_under(path, scope) for scope, pattern in scopes or []):
            out.append(f"TRANSCRIPT: searches[{i}]: no reading call of the session names {source}")
    return out


def search_scope(call: Call, project: Path) -> Path:
    """The directory a Grep or Glob call searches: its path input, else the project directory."""
    scope = call.input.get("path") if isinstance(call.input, dict) else None
    return project / scope if is_text(scope) else project


def words(text: object) -> set[str]:
    """The runs of three or more letters or digits of a text, in any script, case folded; none for a non-string."""
    return {word.casefold() for word in WORD.findall(text)} if isinstance(text, str) else set()


def is_answerer_dispatch(call: Call) -> bool:
    if call.name not in DISPATCH_TOOLS or not isinstance(call.input, dict):
        return False
    agent = call.input.get("subagent_type")
    return isinstance(agent, str) and agent.endswith(ANSWERER_AGENT)


def latest_dispatch(question: str, calls: list[Call]) -> Call | None:
    """Of the answerer dispatches whose prompt holds the question, the one with the latest time, then position."""
    wanted = normalize(question)
    latest: tuple[tuple[str, int], Call] | None = None
    for position, call in enumerate(calls):
        prompt = call.input.get("prompt") if isinstance(call.input, dict) else None
        if is_answerer_dispatch(call) and isinstance(prompt, str) and wanted in normalize(prompt):
            if latest is None or (call.time, position) > latest[0]:
                latest = (call.time, position), call
    return None if latest is None else latest[1]


def answerer_problems(record: dict, transcript: Transcript) -> list[str]:
    """The ANSWERER and SETTLED lines of the dispatch and reply; a reply that cannot be read gives a notice on stderr."""
    question = record["question"] if isinstance(record.get("question"), str) else ""
    dispatch = latest_dispatch(question, transcript.calls)
    if dispatch is None:
        return [NO_DISPATCH]
    result = transcript.results.get(dispatch.id) if dispatch.id else None
    if result is None:
        return [NOT_REPLIED]
    reply = None
    for text in result.texts:
        reply = answers_object(text) or reply
    if reply is None:
        if result.agent_id is None:
            return [NOT_REPLIED]
        if not AGENT_ID.fullmatch(result.agent_id):
            return skipped_reply_check(f"the agent id {result.agent_id!r} is no file name")
        if transcript.subagents is None:
            return skipped_reply_check("the directory of the sub-agent journals is unknown")
        path = transcript.subagents / f"agent-{result.agent_id}.jsonl"
        try:
            reply = read_agent_reply(path)
        except OSError as e:
            return skipped_reply_check(f"cannot read {path}: {e}")
        if reply is None:
            return [NOT_REPLIED]
    return verdict_problems(record, reply)


def skipped_reply_check(reason: str) -> list[str]:
    print(f"the question gate skipped the reply check: {reason}", file=sys.stderr)
    return []


def answers_object(text: str) -> dict | None:
    """The last JSON object in the text that has a list answers; None when there is none."""
    if "answers" not in text:
        return None
    decoder = json.JSONDecoder()
    found = None
    start = text.find("{")
    while start != -1:
        try:
            value, end = decoder.raw_decode(text, start)
        except ValueError:
            start = text.find("{", start + 1)
            continue
        if isinstance(value, dict) and isinstance(value.get("answers"), list):
            found = value
            start = text.find("{", end)
        else:
            start = text.find("{", start + 1)
    return found


def read_agent_reply(path: Path) -> dict | None:
    """The last reply object in the strings of the assistant lines of an agent journal; raises OSError."""
    reply = None
    with open(path, "rb") as f:
        for raw in f:
            if b"answers" not in raw:
                continue
            try:
                line = json.loads(raw.decode("utf-8"))
            except ValueError:
                continue  # a torn or undecodable line holds no finished reply
            if not isinstance(line, dict) or line.get("type") != "assistant":
                continue
            for text in strings(line):
                reply = answers_object(text) or reply
    return reply


def verdict_problems(record: dict, reply: dict) -> list[str]:
    """The line the verdict of the reply's answer to the record's question selects."""
    question = normalize(record["question"]) if isinstance(record.get("question"), str) else ""
    entries = [entry for entry in reply["answers"] if isinstance(entry, dict)]
    answer = next((entry for entry in entries
                   if isinstance(entry.get("question"), str) and normalize(entry["question"]) == question), None)
    if answer is None and len(entries) == 1:
        answer = entries[0]
    if answer is None:
        return [f"ANSWERER: answerer: the reply of the {ANSWERER_AGENT} agent holds no answer to this question; "
                "each answer repeats its question word for word"]
    verdict = answer.get("verdict")
    if verdict in OPEN_VERDICTS:
        return []
    if verdict == "answered":
        own = record.get("answerer")
        if isinstance(own, dict) and own.get("verdict") == "answered":
            return []  # form_problems prints the SETTLED line of the record's own verdict
        return [f"SETTLED: answerer: the {ANSWERER_AGENT} agent answered «{answer.get('quote')}» in "
                f"{answer.get('source')}; use that answer and do not ask"]
    if verdict == "conflict":
        return [f"ANSWERER: answerer: the {ANSWERER_AGENT} agent found two passages that disagree; "
                "ask the question as a conflict with both passages"]
    return [f"ANSWERER: answerer: the reply of the {ANSWERER_AGENT} agent gives no verdict for this question"]


def map_problems(record: dict, project: Path, source_map: list[dict]) -> list[str]:
    sources = [entry.get("source") for _, entry in search_entries(record) if is_text(entry.get("source"))]
    return [f"MAP: sources: {item['name']} is neither searched nor marked \"not searched\" with its reason"
            for item in source_map if not any(covers(source, item, project) for source in sources)]


def covers(source: str, item: dict, project: Path) -> bool:
    path = item.get("path")
    if source in (item["name"], path):
        return True
    if not path or URL.match(source) or URL.match(path):
        return False
    return lies_under(project / source, project / path)


def lies_under(path: Path, directory: Path) -> bool:
    """Whether path, resolved, is directory, resolved, or lies below it; compared by parts, so docs2 is not under docs."""
    inner, outer = path.resolve().parts, directory.resolve().parts
    return inner[:len(outer)] == outer


def record_problems(record: dict, project: Path, transcript: Transcript | None, source_map: list | None) -> list[str]:
    """The problems of a record; None for transcript skips TRANSCRIPT and ANSWERER, None for source_map skips MAP."""
    out = form_problems(record) + quote_problems(record, project)
    if transcript is not None:
        out += transcript_problems(record, project, transcript.search_calls())
        if record.get("kind") == "fact":
            out += answerer_problems(record, transcript)
    if source_map is not None and record.get("kind") == "fact":
        out += map_problems(record, project, source_map)
    return out


def read_json(path: str | Path, what: str) -> object:
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        raise Unreadable(f"cannot read {what} {path}: {e}") from e


def read_record(path: str | Path) -> dict:
    record = read_json(path, "the record")
    if not isinstance(record, dict):
        raise Unreadable(f"cannot read the record {path}: not a JSON object")
    return record


def parts_of_type(value: object, kind: str) -> Iterator[dict]:
    """Every dict at any depth of the value whose type is kind."""
    if isinstance(value, dict):
        if value.get("type") == kind:
            yield value
        for item in value.values():
            yield from parts_of_type(item, kind)
    elif isinstance(value, list):
        for item in value:
            yield from parts_of_type(item, kind)


def read_transcript(path: str | Path, agent_path: str | Path | None = None) -> Transcript:
    """The calls of the session's journals: the main journal, path, agent_path and every subagents/*.jsonl.

    Raises Unreadable when path itself cannot be read; any other journal that cannot be read is skipped.
    """
    given = Path(path)
    if given.parent.name == "subagents":
        session = given.parent.parent
        main: Path | None = Path(f"{session}.jsonl")
    else:
        session, main = given.with_suffix(""), None
    transcript = Transcript([], {}, session / "subagents")
    seen: set[str] = set()

    def read(journal: Path) -> None:
        key = os.path.realpath(journal)
        if key not in seen:
            seen.add(key)
            read_transcript_file(journal, transcript)
            if is_answerer_journal(journal):
                transcript.answerer_agents.add(AGENT_JOURNAL.fullmatch(journal.name).group(1))

    if main is not None and main.is_file():
        try:
            read(main)
        except OSError:
            pass  # the main journal only adds calls; the given journal decides whether the transcript is readable
    try:
        read(given)
    except OSError as e:
        raise Unreadable(f"cannot read the transcript {path}: {e}") from e
    others = [Path(agent_path)] if agent_path is not None else []
    try:
        others += sorted(transcript.subagents.glob("*.jsonl"))
    except OSError:
        pass  # a sub-agent directory that cannot be listed adds no calls
    for journal in others:
        try:
            read(journal)
        except OSError:
            continue  # an unreadable sub-agent journal adds no calls
    return transcript


def is_answerer_journal(journal: Path) -> bool:
    """Whether the agent-<id>.meta.json beside an agent journal names a question-answerer agent."""
    match = AGENT_JOURNAL.fullmatch(journal.name)
    if match is None:
        return False
    try:
        meta = json.loads(journal.with_name(f"agent-{match.group(1)}.meta.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False  # a journal without a readable meta file is no answerer journal by its meta
    agent_type = meta.get("agentType") if isinstance(meta, dict) else None
    return isinstance(agent_type, str) and agent_type.endswith(ANSWERER_AGENT)


def read_transcript_file(path: Path, transcript: Transcript) -> None:
    """Add the calls of one journal and the results of its answerer dispatches to the transcript; raises OSError."""
    match = AGENT_JOURNAL.fullmatch(path.name)
    agent = match.group(1) if match else None
    dispatches: set[str] = set()  # the ids of the answerer dispatches of this file
    with open(path, "rb") as f:
        for raw in f:
            if not (TOOL_USE_LINE.search(raw) or (dispatches and b'"tool_use_id"' in raw
                                                  and any(i.encode("utf-8") in raw for i in dispatches))):
                continue
            try:
                line = json.loads(raw.decode("utf-8"))
            except ValueError:
                continue  # the journal is written while the session runs; a torn line holds no finished call
            time = line.get("timestamp") if isinstance(line, dict) else None
            for part in parts_of_type(line, "tool_use"):
                part_id = part.get("id") if isinstance(part.get("id"), str) else None
                call = Call(part.get("name"), part.get("input"), part_id, time if isinstance(time, str) else "", agent)
                transcript.calls.append(call)
                if part_id and is_answerer_dispatch(call):
                    dispatches.add(part_id)
            for part in parts_of_type(line, "tool_result"):
                if part.get("tool_use_id") in dispatches:
                    result = line.get("toolUseResult") if isinstance(line, dict) else None
                    agent_id = result.get("agentId") if isinstance(result, dict) else None
                    transcript.results[part["tool_use_id"]] = DispatchResult(
                        tuple(strings(part.get("content"))), agent_id if isinstance(agent_id, str) else None)


def read_source_map(path: str | Path) -> list[dict]:
    data = read_json(path, "the source map")
    sources = data.get("sources") if isinstance(data, dict) else None
    if not isinstance(sources, list):
        raise Unreadable(f"cannot read the source map {path}: expected an object with a list \"sources\"")
    for n, item in enumerate(sources):
        if not isinstance(item, dict) or not is_text(item.get("name")) or not isinstance(item.get("path", ""), str):
            raise Unreadable(f"cannot read the source map {path}: sources[{n}] needs a non-empty string name and a string path where present")
    return sources


def read_records(directory: Path) -> tuple[list[tuple[Path, dict]], list[str]]:
    """The records of the directory, newest first, and the names of its *.json files that are no record."""
    found: list[tuple[int, str, Path, dict]] = []
    others: list[str] = []
    for path in directory.glob("*.json"):
        try:
            stamp = path.stat().st_mtime_ns
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            others.append(path.name)
            continue
        if isinstance(record, dict) and is_text(record.get("question")):
            found.append((stamp, path.name, path, record))
        else:
            others.append(path.name)
    found.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return [(path, record) for _, _, path, record in found], sorted(others)


def find_record(text: str, records: list[tuple[Path, dict]]) -> tuple[Path, dict] | None:
    """The first record whose question stands in the text, both normalized."""
    haystack = normalize(text)
    for path, record in records:
        if normalize(record["question"]) in haystack:
            return path, record
    return None


def read_log(path: Path) -> list[dict]:
    entries: list[dict] = []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except ValueError:
                    continue  # a line torn by a crash names no question
                if isinstance(entry, dict):
                    entries.append(entry)
    except FileNotFoundError:
        return []
    except OSError as e:
        raise Unreadable(f"cannot read the gate log {path}: {e}") from e
    return entries


def append_log(path: Path, entries: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        for entry in entries:
            # One write per line in append mode, so two hooks that run at once interleave whole lines.
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def held_before(question: str, log: list[dict]) -> bool:
    wanted = normalize(question)
    return any(entry.get("outcome") == Outcome.HELD.value and isinstance(entry.get("question"), str)
               and wanted in normalize(entry["question"]) for entry in log)


def project_dir(environ: Mapping[str, str], fallback: object) -> Path:
    chosen = environ.get("CLAUDE_PROJECT_DIR") or fallback
    if not is_text(chosen):
        raise ValueError("no project directory: CLAUDE_PROJECT_DIR is unset and the payload has no cwd")
    return Path(os.path.abspath(chosen))


def card_questions(payload: object) -> list[str]:
    if not isinstance(payload, dict):
        raise ValueError("the payload is not a JSON object")
    tool_input = payload.get("tool_input")
    questions = tool_input.get("questions") if isinstance(tool_input, dict) else None
    if not isinstance(questions, list) or not all(isinstance(q, dict) and isinstance(q.get("question"), str) for q in questions):
        raise ValueError("tool_input.questions is not a list of questions with a string question")
    return [q["question"] for q in questions]


def optional_input(read, path: object, what: str) -> object:
    """The input a check of the hook reads, or None with one notice line when it cannot be read."""
    if not is_text(path):
        print(f"the question gate skipped the {what} check: the payload names no {what}", file=sys.stderr)
        return None
    try:
        return read(path)
    except Unreadable as e:
        print(f"the question gate skipped the {what} check: {e}", file=sys.stderr)
        return None


def hook(payload_text: str, environ: Mapping[str, str]) -> int:
    """The PreToolUse hook: 2 holds the card, 0 passes it; with GATE_SWITCH at GATE_OFF every card passes."""
    if environ.get(GATE_SWITCH) == GATE_OFF:
        print(f"the question gate is switched off: {GATE_SWITCH} is {GATE_OFF}", file=sys.stderr)
        return 0
    # The isolation point: a fault of the gate itself lets the card pass, because a hook that
    # blocked on its own failure would stop every question the agent asks.
    try:
        return hold_or_pass(json.loads(payload_text), environ)
    except Exception as e:  # noqa: BLE001 - the isolation point above
        print(f"the question gate let the card pass: {type(e).__name__}: {e}", file=sys.stderr)
        return 0


def hold_or_pass(payload: object, environ: Mapping[str, str]) -> int:
    questions = card_questions(payload)
    if not questions:
        return 0
    project = project_dir(environ, payload.get("cwd"))
    records, others = read_records(project / RECORDS)
    found = [find_record(text, records) for text in questions]

    def line(text: str, hit: tuple[Path, dict] | None, outcome: Outcome, problems: list[str]) -> dict:
        entry = {"time": datetime.now(timezone.utc).isoformat(timespec="seconds"), "session": payload.get("session_id")}
        if "agent_id" in payload:
            entry["agent"] = payload["agent_id"]
        kind = hit[1].get("kind") if hit else None
        return {**entry, "question": text, "kind": kind, "outcome": outcome.value, "problems": problems}

    if payload.get("permission_mode") == "plan":
        print("the question gate let the card pass: plan mode, where the session cannot write a search record", file=sys.stderr)
        append_log(project / LOG, [line(text, hit, Outcome.PASSED_PLAN_MODE, []) for text, hit in zip(questions, found)])
        return 0
    transcript = source_map = None
    if any(found):
        agent_path = payload.get("agent_transcript_path")
        transcript = optional_input(lambda path: read_transcript(path, agent_path if is_text(agent_path) else None),
                                    payload.get("transcript_path"), "transcript")
        if (project / SOURCES).exists():
            source_map = optional_input(read_source_map, str(project / SOURCES), "source map")
    log: list[dict] | None = None
    outcomes: list[tuple[str, tuple[Path, dict] | None, Outcome, list[str]]] = []
    for text, hit in zip(questions, found):
        if hit is None:
            problems = [f"no record in {project / RECORDS} whose question stands in this card"
                        + (f"; files there that are no readable record: {', '.join(others)}" if others else "")]
            outcome = Outcome.HELD
        else:
            record = hit[1]
            problems = record_problems(record, project, transcript, source_map)
            if not problems:
                outcome = Outcome.PASSED
            elif record.get("asked_before") is True:
                log = read_log(project / LOG) if log is None else log
                outcome = Outcome.PASSED_ASKED_TWICE if held_before(record["question"], log) else Outcome.HELD
            else:
                outcome = Outcome.HELD
        outcomes.append((text, hit, outcome, problems))
    held = [(n, item) for n, item in enumerate(outcomes, 1) if item[2] is Outcome.HELD]
    if held:
        outcomes = [item if item[2] is Outcome.HELD else (*item[:2], Outcome.WAITED, item[3]) for item in outcomes]
    append_log(project / LOG, [line(*item) for item in outcomes])
    if not held:
        return 0
    for n, (text, _, _, problems) in held:
        print(f"question {n}: {text}", file=sys.stderr)
        for problem in problems:
            print(f"  {problem}", file=sys.stderr)
    codes = {problem.split(":", 1)[0] for _, (_, hit, _, problems) in held if hit for problem in problems}
    print(hold_text(codes, any(hit is None for _, (_, hit, _, _) in held)), file=sys.stderr)
    return 2


def hold_text(codes: set[str], unrecorded: bool) -> str:
    """The repair of each problem code present, between the opening and the closing line."""
    lines = [HOLD_OPENING] + ([NO_RECORD_REPAIR] if unrecorded else [])
    lines += [repair for code, repair in REPAIRS if code in codes]
    return "\n".join(lines + [HOLD_CLOSING])


def ends_in_question(message: str) -> bool:
    lines = [line for line in message.splitlines() if line.strip()]
    return bool(lines) and TAIL.sub("", lines[-1]).endswith("?")


def hook_stop(payload_text: str, environ: Mapping[str, str]) -> int:
    """The Stop and SubagentStop hook: prints a block once per session and message; always 0."""
    if environ.get(STOP_SWITCH) != "1" or environ.get(GATE_SWITCH) == GATE_OFF:
        return 0
    # The isolation point: a fault of the gate itself lets the stop through.
    try:
        if not stop_blocked(json.loads(payload_text), environ):
            return 0
    except Exception as e:  # noqa: BLE001 - the isolation point above
        print(f"the question gate let the stop through: {type(e).__name__}: {e}", file=sys.stderr)
        return 0
    print(json.dumps({"decision": "block", "reason": STOP_GUIDANCE}))
    return 0


def stop_blocked(payload: object, environ: Mapping[str, str]) -> bool:
    """Whether to block the stop; the block is recorded in the state before this returns true."""
    if not isinstance(payload, dict) or not is_text(payload.get("session_id")):
        raise ValueError("the payload is not an object with a string session_id")
    message = payload.get("last_assistant_message")
    if payload.get("stop_hook_active") is True or not isinstance(message, str) or not ends_in_question(message):
        return False
    project = project_dir(environ, payload.get("cwd"))
    records, _ = read_records(project / RECORDS)
    if find_record(message, records):
        return False
    digest = hashlib.sha256(message.encode("utf-8")).hexdigest()
    state = project / STOP / f"{SESSION_UNSAFE.sub('_', payload['session_id'])}.json"
    blocked = read_blocked(state)
    if digest in blocked:
        return False
    state.parent.mkdir(parents=True, exist_ok=True)
    temporary = state.with_name(f"{state.name}.{os.getpid()}.tmp")
    temporary.write_text(json.dumps({"blocked": blocked + [digest]}) + "\n", encoding="utf-8")
    os.replace(temporary, state)
    return True


def read_blocked(path: Path) -> list[str]:
    """The hashes of the messages already blocked in the session; a missing file holds none."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []
    if not isinstance(data, dict) or not isinstance(data.get("blocked"), list):
        raise ValueError(f"{path}: expected an object with a list \"blocked\"")
    return [str(item) for item in data["blocked"]]


def sample(project: Path, share: Fraction) -> list[dict]:
    """ceil(share × n) of the n distinct held questions of the log, each as its latest held line, in log order."""
    latest: dict[str, tuple[int, dict]] = {}
    for index, entry in enumerate(read_log(project / LOG)):
        if entry.get("outcome") == Outcome.HELD.value and isinstance(entry.get("question"), str):
            latest[normalize(entry["question"])] = (index, entry)
    count = min(len(latest), math.ceil(share * len(latest)))
    return [entry for _, entry in sorted(random.sample(list(latest.values()), count), key=lambda item: item[0])]


def share_value(text: str) -> Fraction:
    try:
        share = Fraction(text)
    except (ValueError, ZeroDivisionError) as e:
        raise argparse.ArgumentTypeError(f"not a number: {text}") from e
    if not 0 < share <= 1:
        raise argparse.ArgumentTypeError(f"the share {text} is outside (0, 1]")
    return share


def main(argv: list[str] | None = None, environ: Mapping[str, str] | None = None) -> int:
    environ = os.environ if environ is None else environ
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--hook", action="store_true", help="the PreToolUse hook on AskUserQuestion; payload on stdin")
    parser.add_argument("--hook-stop", action="store_true", help="the hook on Stop and SubagentStop; payload on stdin")
    commands = parser.add_subparsers(dest="command")
    check = commands.add_parser("check", help="check one search record")
    check.add_argument("record")
    check.add_argument("--transcript", help="the session transcript, JSONL")
    check.add_argument("--sources", help="the source map, JSON")
    draw = commands.add_parser("sample", help="print a random share of the held questions")
    draw.add_argument("--share", type=share_value, default=Fraction(1, 10), help="a number in (0, 1]; default 0.1")
    draw.add_argument("--dir", help="the project directory; default $CLAUDE_PROJECT_DIR, else the working directory")
    args = parser.parse_args(argv)
    if args.hook or args.hook_stop:
        try:
            payload_text = sys.stdin.read()
        except Exception as e:  # noqa: BLE001 - a hook never blocks on its own failure
            print(f"the question gate let the call pass: {type(e).__name__}: {e}", file=sys.stderr)
            return 0
        return hook(payload_text, environ) if args.hook else hook_stop(payload_text, environ)
    if args.command == "check":
        return run_check(args, environ)
    if args.command == "sample":
        try:
            drawn = sample(project_dir(environ, args.dir or os.getcwd()), args.share)
        except Unreadable as e:
            print(e, file=sys.stderr)
            return 2
        for entry in drawn:
            print(json.dumps(entry, ensure_ascii=False))
        return 0
    parser.print_usage(sys.stderr)
    return 2


def run_check(args: argparse.Namespace, environ: Mapping[str, str]) -> int:
    try:
        record = read_record(args.record)
        transcript = read_transcript(args.transcript) if args.transcript else None
        source_map = read_source_map(args.sources) if args.sources else None
    except Unreadable as e:
        print(e, file=sys.stderr)
        return 2
    problems = record_problems(record, project_dir(environ, os.getcwd()), transcript, source_map)
    for problem in problems:
        print(problem)
    return 1 if problems else 0


def utf8_streams() -> None:
    """The standard streams carry UTF-8 on every platform; Python gives a pipe the system code page on Windows."""
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure:
            reconfigure(encoding="utf-8")


if __name__ == "__main__":
    utf8_streams()
    sys.exit(main())
