"""question_gate.py: the search record of a question, checked before the question reaches a person."""
from __future__ import annotations

import contextlib
import copy
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2]
SCRIPTS = SKILL / "scripts"
PLUGIN = SKILL.parents[1]
sys.path.insert(0, str(SCRIPTS))
import question_gate as qg  # noqa: E402

PASSAGE = "Rows without a value in any column are not written."
# The example record of SKILL.md § The gate.
EXAMPLE = {
    "question": "What does the requirement say the export does with empty rows?",
    "kind": "fact",
    "changes": "skip: the patch stays as it is; keep: the writer emits a blank line",
    "searches": [
        {"source": "docs/export.md", "looked_for": "empty rows", "result": "not found"},
        {"source": "tracker export", "looked_for": "empty rows", "result": "could not read", "reason": "the token has expired"},
    ],
    "answerer": {"verdict": "not in the sources"},
}
WHY = "Only the operator can grant access to the production account."
PERSON = {kind: {"question": f"May I go ahead ({kind})?", "kind": kind, "changes": "yes: the push runs; no: the branch waits", "why_person": WHY}
          for kind in ("consent", "action", "obligation")}
PERSON["intent"] = {"question": "Which of the two layouts do you want?", "kind": "intent", "changes": "a: one file; b: two files", "why_person": WHY,
                    "searches": [{"source": "ledger", "result": "not searched", "reason": "the project keeps no ledger"}]}
CONFLICT = {"question": "Which timeout is right?", "kind": "conflict", "changes": "250: fewer retries; 400: later acknowledgments",
            "searches": [{"source": "https://a.example/spec", "looked_for": "timeout", "result": "quote", "quote": "250 ms"},
                         {"source": "https://b.example/spec", "looked_for": "timeout", "result": "quote", "quote": "400 ms"}]}
ANSWERER_CALL = ("Agent", {"subagent_type": "evidence-based-authoring:question-answerer",
                           "prompt": "Answer from the sources.\n1. WHAT does the requirement say the export\n does with empty rows?"})
CHILD_ENV = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_PROJECT_DIR", qg.STOP_SWITCH, qg.GATE_SWITCH)}

# The hold text of the design, word for word.
OPENING = ("The question gate held this card. First try to settle the question yourself: the skill checking-before-asking "
           "gives the steps.")
NO_RECORD = (
    'No record: write the search record, one JSON file in .claude/checking-before-asking/records/ of the project: '
    '{"question": the question sentence of the card word for word, "kind": fact | intent | consent | action | conflict | '
    'obligation, "changes": what each answer changes, "searches": [{"source", "looked_for", "result": quote | not found | '
    'could not read | not searched, "quote" or "reason"}], and for a fact "answerer": {"verdict": "not in the sources"} '
    'after the question-answerer agent has tried; for the other kinds "why_person": why the person alone can answer}.')
REPAIR = {
    "FORM": "FORM: repair the field the line names. The skill checking-before-asking, section The gate, gives the form of a search record.",
    "QUOTE": "QUOTE: copy the passage from the file character for character, and name the file that holds it.",
    "TRANSCRIPT": ("TRANSCRIPT: read or search the source with Read, Grep, Glob or a shell command that names it by the path the "
                   "search record gives, then send the same card again. A call made a moment ago may be missing from the journal: "
                   "after such a call, send the same card again."),
    "ANSWERER": ("ANSWERER: dispatch the question-answerer agent with the question word for word and the sources, wait for its "
                 "reply, and write its verdict into the search record."),
    "SETTLED": "SETTLED: use the quoted answer and do not ask.",
    "MAP": 'MAP: search the source the line names, or add it to the search record as "not searched" with its reason.',
}
CLOSING = ('When the reason of a hold does not answer the question, set "asked_before": true in the search record and send '
           'the same card again: it then passes.')

# The problem lines of the reply check, word for word.
SETTLED_BY_REPLY = (f"SETTLED: answerer: the question-answerer agent answered «{PASSAGE}» in docs/export.md; "
                    "use that answer and do not ask")
CONFLICT_IN_REPLY = ("ANSWERER: answerer: the question-answerer agent found two passages that disagree; "
                     "ask the question as a conflict with both passages")
NO_VERDICT = "ANSWERER: answerer: the reply of the question-answerer agent gives no verdict for this question"
NO_ANSWER = ("ANSWERER: answerer: the reply of the question-answerer agent holds no answer to this question; "
             "each answer repeats its question word for word")
NOT_REPLIED = "ANSWERER: answerer: the question-answerer agent has not replied yet; wait for its reply"
NOT_IN_THE_SOURCES = {"answers": [{"id": "q1", "verdict": "not in the sources", "searched": ["docs/export.md"]}]}


def fact(*searches, **fields) -> dict:
    record = copy.deepcopy(EXAMPLE)
    if searches:
        record["searches"] = list(searches)
    record.update(fields)
    return record


def where(problems: list[str]) -> set[tuple[str, str]]:
    """The code and the field of each problem line."""
    return {tuple(p.split(": ", 2)[:2]) for p in problems}


def codes(problems: list[str]) -> set[str]:
    return {p.split(":", 1)[0] for p in problems}


def tool_use(name: str, call_input: dict, use_id: str = "toolu_1") -> dict:
    return {"type": "tool_use", "id": use_id, "name": name, "input": call_input}


def assistant(*parts: dict, time: str | None = None) -> str:
    line = {"type": "assistant", "message": {"role": "assistant", "content": list(parts)}}
    return json.dumps(line if time is None else {**line, "timestamp": time})


def said(text: str) -> str:
    """An assistant line whose one part is the text."""
    return assistant({"type": "text", "text": text})


def dispatch(use_id: str = "toolu_a", time: str = "2026-12-18T10:00:00.000Z", question: str = EXAMPLE["question"]) -> str:
    """A line that dispatches the question-answerer agent with the question."""
    return assistant(tool_use("Agent", {"subagent_type": "evidence-based-authoring:question-answerer",
                                        "prompt": f"Answer from the sources.\n1. {question}"}, use_id), time=time)


def result(use_id: str, text: str, agent_id: str | None = None) -> str:
    """The result line of a call; agent_id marks an agent that runs in the background."""
    line = {"type": "user", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": use_id, "content": [{"type": "text", "text": text}]}]}}
    if agent_id is not None:
        line["toolUseResult"] = {"isAsync": True, "status": "async_launched", "agentId": agent_id}
    return json.dumps(line)


def reply(*answers: dict) -> str:
    return "Here is the result.\n" + json.dumps({"answers": list(answers)})


def transcript(*pairs: tuple[str, object]) -> qg.Transcript:
    """The calls of the pairs; each answerer dispatch among them has the reply "not in the sources"."""
    calls = [qg.Call(name, call_input, f"toolu_{n}") for n, (name, call_input) in enumerate(pairs)]
    answered = qg.DispatchResult((json.dumps(NOT_IN_THE_SOURCES),), None)
    return qg.Transcript(calls, {call.id: answered for call in calls if qg.is_answerer_dispatch(call)})


def answerer_lines(problems: list[str]) -> list[str]:
    return [p for p in problems if p.startswith(("ANSWERER:", "SETTLED:"))]


def run_script(*args, stdin: str = "", cwd: Path | None = None, **env) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(SCRIPTS / "question_gate.py"), *args], input=stdin, capture_output=True,
                          text=True, cwd=cwd, env={**CHILD_ENV, **env})


class ProjectCase(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory(prefix="question-gate-")
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def write(self, relative: str, content) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content if isinstance(content, str) else json.dumps(content), encoding="utf-8")
        return path

    def journal(self, relative: str, *lines: str) -> Path:
        return self.write(relative, "".join(line + "\n" for line in lines))

    def problems(self, record: dict, transcript=None, source_map=None) -> list[str]:
        return qg.record_problems(record, self.root, transcript, source_map)


class HookCase(ProjectCase):
    def record(self, name: str, record: dict, mtime_ns: int | None = None) -> Path:
        path = self.write(f".claude/checking-before-asking/records/{name}", record)
        if mtime_ns is not None:
            os.utime(path, ns=(mtime_ns, mtime_ns))
        return path

    def payload(self, *questions: str, **fields) -> str:
        transcript = self.write("session.jsonl", "")
        payload = {"session_id": "s1", "transcript_path": str(transcript), "cwd": str(self.root), "hook_event_name": "PreToolUse",
                   "tool_name": "AskUserQuestion",
                   "tool_input": {"questions": [{"question": q, "header": "Push", "options": []} for q in questions]}}
        payload.update(fields)
        return json.dumps(payload)

    def hook(self, *questions: str, workdir: Path | None = None, env: dict | None = None, **fields) -> subprocess.CompletedProcess:
        return run_script("--hook", stdin=self.payload(*questions, **fields), cwd=workdir or self.root, **(env or {}))

    def hook_here(self, *questions: str, **fields) -> tuple[int, str]:
        """The exit status and the stderr of the hook run in this process, with the payload's cwd as the project."""
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            status = qg.hook(self.payload(*questions, **fields), {})
        return status, stderr.getvalue()

    def log(self) -> list[dict]:
        path = self.root / ".claude/checking-before-asking/gate-log.jsonl"
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []


class Form(ProjectCase):
    def test_the_skill_example_record_holds(self):
        self.assertEqual(self.problems(EXAMPLE), [])

    def test_a_record_lacking_a_field_its_kind_requires_has_a_form_problem(self):
        for record in [EXAMPLE, CONFLICT, *PERSON.values()]:
            with self.subTest(holds=record["kind"]):
                self.assertEqual(self.problems(record), [])
        cases = [(EXAMPLE, "question", "question"), (EXAMPLE, "changes", "changes"), (EXAMPLE, "searches", "searches"),
                 (EXAMPLE, "answerer", "answerer.verdict"), (PERSON["intent"], "searches", "searches")]
        cases += [(record, "why_person", "why_person") for record in PERSON.values()]
        for record, field, place in cases:
            with self.subTest(kind=record["kind"], without=field):
                lacking = {k: v for k, v in record.items() if k != field}
                self.assertIn(("FORM", place), where(self.problems(lacking)))
        with self.subTest(kind="guess"):
            self.assertIn(("FORM", "kind"), where(self.problems(fact(kind="guess"))))

    def test_a_fact_takes_either_verdict_that_leaves_the_question_open(self):
        for verdict in ("not in the sources", "for the person"):
            with self.subTest(verdict=verdict):
                self.assertEqual(qg.form_problems(fact(answerer={"verdict": verdict})), [])
        self.assertEqual(codes(qg.form_problems(fact(answerer={"verdict": "conflict"}))), {"FORM"})

    def test_an_answered_verdict_is_settled_by_its_quote(self):
        record = fact(answerer={"verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"})
        settled = [p for p in self.problems(record) if p.startswith("SETTLED: answerer: ")]
        self.assertEqual(len(settled), 1)
        self.assertIn(PASSAGE, settled[0])
        self.assertIn("docs/export.md", settled[0])

    def test_a_fact_with_no_entry_searched_has_nothing_searched(self):
        unread = {"source": "tracker", "looked_for": "rows", "result": "could not read", "reason": "the token has expired"}
        skipped = {"source": "wiki", "result": "not searched", "reason": "the wiki is down"}
        self.assertIn("FORM: searches: nothing was searched", self.problems(fact(unread, skipped)))
        found_nothing = {"source": "docs/export.md", "looked_for": "rows", "result": "not found"}
        self.assertEqual(self.problems(fact(unread, skipped, found_nothing)), [])

    def test_each_result_carries_its_own_field(self):
        cases = {
            "quote without quote": ({"source": "a.md", "looked_for": "x", "result": "quote"}, "searches[0]"),
            "could not read without reason": ({"source": "a.md", "looked_for": "x", "result": "could not read"}, "searches[0]"),
            "not searched without reason": ({"source": "a.md", "result": "not searched"}, "searches[0]"),
            "a result outside the four": ({"source": "a.md", "looked_for": "x", "result": "maybe"}, "searches[0]"),
        }
        found = {"source": "b.md", "looked_for": "x", "result": "not found"}
        for name, (entry, place) in cases.items():
            with self.subTest(name):
                self.assertIn(("FORM", place), where(self.problems(fact(entry, found))))
        with self.subTest("asked_before as a string"):
            self.assertIn(("FORM", "asked_before"), where(self.problems(fact(asked_before="yes"))))

    def test_a_conflict_needs_two_quotes_from_two_sources(self):
        one = dict(CONFLICT, searches=CONFLICT["searches"][:1])
        same = dict(CONFLICT, searches=[CONFLICT["searches"][0], dict(CONFLICT["searches"][1], source="https://a.example/spec")])
        for name, record in {"one quote": one, "two quotes of one source": same}.items():
            with self.subTest(name):
                self.assertIn(("FORM", "searches"), where(self.problems(record)))
        self.assertEqual(self.problems(CONFLICT), [])


class Quotes(ProjectCase):
    def setUp(self):
        super().setUp()
        self.file = self.write("docs/export.md", "# Export\n\nRows without a value in any\n   column are not written.\n")

    def quote(self, source: str, passage: str = PASSAGE) -> dict:
        return {"source": source, "looked_for": "empty rows", "result": "quote", "quote": passage}

    def test_a_quote_stands_in_its_file_by_collapsed_white_space(self):
        for source in ("docs/export.md", str(self.file)):
            with self.subTest(source=source):
                self.assertNotIn("QUOTE", codes(self.problems(fact(self.quote(source)))))

    def test_a_quote_absent_from_its_file_is_a_problem(self):
        self.assertIn(("QUOTE", "searches[0]"), where(self.problems(fact(self.quote("docs/export.md", "Empty rows are dropped.")))))

    def test_a_quote_from_a_url_is_not_read(self):
        self.assertNotIn("QUOTE", codes(self.problems(fact(self.quote("https://example.org/docs/export.md", "Empty rows are dropped.")))))

    def test_a_quote_naming_a_directory_is_a_problem(self):
        self.assertIn(("QUOTE", "searches[0]"), where(self.problems(fact(self.quote("docs")))))

    def test_a_quote_from_a_path_that_does_not_exist_is_a_problem(self):
        for source in ("docs/missing.md", "export spec"):
            with self.subTest(source=source):
                line = f"QUOTE: searches[0]: {source} is no file that exists; a quoted passage names the file that holds it"
                self.assertIn(line, self.problems(fact(self.quote(source))))
        conflict = dict(CONFLICT, searches=[dict(entry, source=name) for entry, name in zip(CONFLICT["searches"], ("spec a", "spec b"))])
        self.assertEqual(where(self.problems(conflict)), {("QUOTE", "searches[0]"), ("QUOTE", "searches[1]")})


class Transcript(ProjectCase):
    def setUp(self):
        super().setUp()
        self.file = self.write("docs/export.md", PASSAGE)

    def calls(self, *lines: str) -> qg.Transcript:
        """The transcript of one journal of the lines, after a dispatch of the answerer that replied "not in the sources"."""
        answered = [assistant(tool_use(*ANSWERER_CALL, use_id="toolu_a")), result("toolu_a", json.dumps(NOT_IN_THE_SOURCES))]
        return qg.read_transcript(self.journal("session.jsonl", *answered, *lines))

    def test_a_local_source_no_call_names_is_a_problem(self):
        calls = self.calls(assistant(tool_use("Read", {"file_path": str(self.root / "README.md")})))
        self.assertEqual(where(self.problems(EXAMPLE, calls)), {("TRANSCRIPT", "searches[0]")})

    def test_a_call_names_the_source_as_written_or_absolute_at_any_depth(self):
        nested = json.dumps({"type": "progress", "data": {"message": {"message": {"content": [
            tool_use("Read", {"file_path": str(self.file)})]}}}})
        cases = {
            "a relative path in a Grep call": assistant(tool_use("Grep", {"pattern": "empty rows", "path": "docs/export.md"})),
            "an absolute path in a Read call": assistant(tool_use("Read", {"file_path": str(self.file)})),
            "the real path in a Read call": assistant(tool_use("Read", {"file_path": os.path.realpath(self.file)})),
            "a tool_use nested in a progress entry": nested,
        }
        for name, line in cases.items():
            with self.subTest(name):
                self.assertEqual(self.problems(EXAMPLE, self.calls(line)), [])

    def test_not_searched_entries_need_no_call(self):
        record = fact({"source": "docs/export.md", "result": "not searched", "reason": "the answerer read it"})
        self.assertNotIn("TRANSCRIPT", codes(self.problems(record, transcript(ANSWERER_CALL))))

    def test_a_write_of_the_record_confirms_no_source(self):
        record_path = self.root / ".claude/checking-before-asking/records/export.json"
        calls = self.calls(assistant(tool_use("Write", {"file_path": str(record_path), "content": json.dumps(EXAMPLE)})))
        self.assertEqual(where(self.problems(EXAMPLE, calls)), {("TRANSCRIPT", "searches[0]")})

    def test_a_shell_call_on_the_records_directory_confirms_no_source(self):
        command = f"cat > .claude/checking-before-asking/records/export.json <<'EOF'\n{json.dumps(EXAMPLE)}\nEOF"
        calls = self.calls(assistant(tool_use("Bash", {"command": command})))
        self.assertEqual(where(self.problems(EXAMPLE, calls)), {("TRANSCRIPT", "searches[0]")})

    def test_the_answerer_dispatch_confirms_no_source(self):
        call = ("Agent", {"subagent_type": "evidence-based-authoring:question-answerer",
                          "prompt": f"{EXAMPLE['question']}\nSources: docs/export.md, the tracker export"})
        self.assertEqual(where(self.problems(EXAMPLE, transcript(call))), {("TRANSCRIPT", "searches[0]")})

    def test_a_shell_read_through_a_variable_names_the_last_two_path_parts(self):
        record = fact({"source": str(self.file), "looked_for": "empty rows", "result": "not found"})
        two_parts = ("Bash", {"command": "P=/x; sed -n 1,5p $P/docs/export.md"})
        self.assertEqual(self.problems(record, transcript(two_parts, ANSWERER_CALL)), [])
        last_part = ("Bash", {"command": "P=/x/docs; sed -n 1,5p $P/export.md"})
        self.assertEqual(where(self.problems(record, transcript(last_part, ANSWERER_CALL))), {("TRANSCRIPT", "searches[0]")})

    def test_a_grep_or_glob_scope_above_the_source_names_it_by_a_word_of_looked_for(self):
        self.write("docs2/export.md", PASSAGE)
        passing = {
            "Grep in the directory above, a word of looked_for": ("Grep", {"pattern": "Empty", "path": "docs"}),
            "Grep without path, a word of looked_for": ("Grep", {"pattern": "rows?\\s+skipped"}),
            "Glob in the project, a word of looked_for": ("Glob", {"pattern": "**/*rows*", "path": str(self.root)}),
            "Grep on the source file, any pattern": ("Grep", {"pattern": "timeout", "path": "docs/export.md"}),
        }
        for name, call in passing.items():
            with self.subTest(name):
                self.assertEqual(self.problems(EXAMPLE, transcript(call, ANSWERER_CALL)), [])
        failing = {
            "Grep in the directory above, no word of looked_for": ("docs/export.md", "empty rows", ("Grep", {"pattern": "timeout", "path": "docs"})),
            "Grep without path, no word of looked_for": ("docs/export.md", "empty rows", ("Grep", {"pattern": "timeout|em|ro"})),
            "an entry without looked_for": ("docs/export.md", None, ("Grep", {"pattern": "empty rows"})),
            "Grep in a sibling directory": ("docs/export.md", "empty rows", ("Grep", {"pattern": "empty rows", "path": "docs2"})),
            "Grep in a directory whose name is a prefix": ("docs2/export.md", "empty rows", ("Grep", {"pattern": "empty rows", "path": "docs"})),
        }
        for name, (source, looked_for, call) in failing.items():
            with self.subTest(name):
                entry = {"source": source, "looked_for": looked_for, "result": "not found"}
                record = fact({k: v for k, v in entry.items() if v is not None})
                self.assertIn(("TRANSCRIPT", "searches[0]"), where(self.problems(record, transcript(call, ANSWERER_CALL))))

    def test_a_cyrillic_word_of_looked_for_matches_without_regard_to_case(self):
        record = fact({"source": "docs/export.md", "looked_for": "пустые строки", "result": "not found"})
        self.assertEqual(self.problems(record, transcript(("Grep", {"pattern": "ПУСТЫЕ"}), ANSWERER_CALL)), [])
        self.assertEqual(where(self.problems(record, transcript(("Grep", {"pattern": "пус"}), ANSWERER_CALL))),
                         {("TRANSCRIPT", "searches[0]")})

    def test_an_address_is_confirmed_by_a_fetch_alone(self):
        address = "https://example.org/spec"
        record = fact({"source": address, "looked_for": "empty rows", "result": "not found"})
        line = f"TRANSCRIPT: searches[0]: no WebFetch or Bash call of the session names {address}"
        self.assertEqual(self.problems(record, transcript(ANSWERER_CALL)), [line])
        self.assertEqual(self.problems(record, transcript(("Read", {"file_path": address}), ANSWERER_CALL)), [line])
        fetch = ("WebFetch", {"url": address, "prompt": "What happens to empty rows?"})
        self.assertEqual(self.problems(record, transcript(fetch, ANSWERER_CALL)), [])

    def test_a_fact_needs_a_question_answerer_dispatch(self):
        read = ("Read", {"file_path": "docs/export.md"})
        question = EXAMPLE["question"]
        passing = {
            "Agent with the plugin's agent": ANSWERER_CALL,
            "Task with the bare agent name": ("Task", {"subagent_type": "question-answerer", "prompt": question}),
        }
        failing = {
            "another agent": ("Agent", {"subagent_type": "general-purpose", "prompt": question}),
            "a dispatch whose prompt lacks the question": ("Agent", {"subagent_type": "question-answerer", "prompt": "Answer the export questions."}),
        }
        for name, call in passing.items():
            with self.subTest(name):
                self.assertNotIn("ANSWERER", codes(self.problems(EXAMPLE, transcript(read, call))))
        for name, call in failing.items():
            with self.subTest(name):
                self.assertIn(("ANSWERER", "answerer"), where(self.problems(EXAMPLE, transcript(read, call))))
        with self.subTest("an intent record"):
            self.assertEqual(self.problems(PERSON["intent"], transcript()), [])

    def test_a_line_that_is_not_json_is_skipped(self):
        path = self.journal("session.jsonl", '{"type": "tool_use", "name": "Read", "inp', assistant(tool_use("Read", {"file_path": "docs/export.md"})))
        calls = qg.read_transcript(path).calls
        self.assertEqual([(call.name, call.input) for call in calls], [("Read", {"file_path": "docs/export.md"})])


class Journals(HookCase):
    READ = assistant(tool_use("Read", {"file_path": "docs/export.md"}))

    def setUp(self):
        super().setUp()
        self.write("docs/export.md", PASSAGE)
        self.intent = dict(PERSON["intent"], searches=[{"source": "docs/export.md", "looked_for": "layouts", "result": "not found"}])

    def test_a_read_in_another_journal_of_the_session_confirms_the_source(self):
        main = self.journal("s.jsonl", said("Starting."))
        self.journal("s/subagents/agent-1.jsonl", self.READ)
        (self.root / "s/subagents/agent-3.jsonl").mkdir()
        self.journal("t/subagents/agent-1.jsonl", self.READ)
        given = {"the main journal": main, "a sub-agent journal": self.journal("s/subagents/agent-2.jsonl", said("Done.")),
                 "a sub-agent journal without a main journal": self.journal("t/subagents/agent-2.jsonl", said("Done."))}
        for name, path in given.items():
            with self.subTest(name):
                self.assertEqual(self.problems(self.intent, qg.read_transcript(path)), [])
        with self.subTest("a session without the read"):
            alone = qg.read_transcript(self.journal("u.jsonl", said("Starting.")))
            self.assertEqual(where(self.problems(self.intent, alone)), {("TRANSCRIPT", "searches[0]")})

    def test_the_answerer_journal_confirms_no_source(self):
        self.write("docs/other.md", "Other.")
        self.write("docs/third.md", "Third.")
        record = fact(*[{"source": f"docs/{name}.md", "looked_for": "empty rows", "result": "not found"} for name in ("export", "other", "third")])
        main = self.journal("s.jsonl", dispatch(), result("toolu_a", "Async agent launched successfully.", agent_id="a1"))
        self.journal("s/subagents/agent-a1.jsonl", self.READ, said(json.dumps(NOT_IN_THE_SOURCES)))
        self.journal("s/subagents/agent-b2.jsonl", assistant(tool_use("Read", {"file_path": "docs/other.md"})))
        self.journal("s/subagents/agent-c3.jsonl", assistant(tool_use("Read", {"file_path": "docs/third.md"})))
        self.write("s/subagents/agent-c3.meta.json", {"agentType": "evidence-based-authoring:question-answerer"})
        self.write("s/subagents/agent-b2.meta.json", {"agentType": "general-purpose"})
        problems = self.problems(record, qg.read_transcript(main))
        self.assertEqual(where(problems), {("TRANSCRIPT", "searches[0]"), ("TRANSCRIPT", "searches[2]")})

    def test_the_hook_reads_the_agent_transcript_of_the_payload(self):
        self.record("intent.json", self.intent)
        agent = self.journal("elsewhere/agent-x.jsonl", self.READ)
        self.assertEqual(self.hook_here(self.intent["question"])[0], 2)
        self.assertEqual(self.hook_here(self.intent["question"], agent_transcript_path=str(agent)), (0, ""))


class Replies(ProjectCase):
    def setUp(self):
        super().setUp()
        self.write("docs/export.md", PASSAGE)

    def check(self, *main_lines: str, record: dict = EXAMPLE, **agents: list[str]) -> list[str]:
        """The ANSWERER and SETTLED lines of the record against the session s.jsonl and its agents' journals."""
        for agent_id, lines in agents.items():
            self.journal(f"s/subagents/agent-{agent_id}.jsonl", *lines)
        return answerer_lines(self.problems(record, qg.read_transcript(self.journal("s.jsonl", *main_lines))))

    def in_both_forms(self, text: str) -> dict[str, list[str]]:
        """The reply text returned in the foreground, and written by an agent run in the background."""
        return {"foreground": self.check(dispatch(), result("toolu_a", text)),
                "background": self.check(dispatch(), result("toolu_a", "Async agent launched successfully.", agent_id="a1"),
                                         a1=[said("Searching the docs."), said(text)])}

    def test_each_verdict_of_the_reply_gives_its_line(self):
        other = "What does the requirement say the import does with empty rows?"
        cases = {
            "answered": (reply({"id": "q1", "verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"}), [SETTLED_BY_REPLY]),
            "conflict": (reply({"id": "q1", "verdict": "conflict", "quotes": [{"quote": "a", "source": "a.md"}, {"quote": "b", "source": "b.md"}]}),
                         [CONFLICT_IN_REPLY]),
            "not in the sources": (reply({"id": "q1", "verdict": "not in the sources"}), []),
            "for the person": (reply({"id": "q1", "verdict": "for the person"}), []),
            "another verdict": (reply({"id": "q1", "verdict": "probably"}), [NO_VERDICT]),
            "no verdict": (reply({"id": "q1"}), [NO_VERDICT]),
            "no entry for the question": (reply({"id": "q1", "question": other, "verdict": "answered"},
                                                {"id": "q2", "question": "Which layout?", "verdict": "for the person"}), [NO_ANSWER]),
        }
        for name, (text, expected) in cases.items():
            for form, lines in self.in_both_forms(text).items():
                with self.subTest(name, form=form):
                    self.assertEqual(lines, expected)

    def test_a_reply_not_written_yet_is_waited_for(self):
        cases = {
            "no result line": self.check(dispatch()),
            "a foreground result without the reply": self.check(dispatch(), result("toolu_a", "I ran out of turns.")),
            "an agent journal without the reply": self.check(dispatch(), result("toolu_a", "Async agent launched successfully.", agent_id="a1"),
                                                             a1=[said("Searching the docs.")]),
        }
        for name, lines in cases.items():
            with self.subTest(name):
                self.assertEqual(lines, [NOT_REPLIED])

    def test_a_missing_agent_journal_skips_the_reply_check_with_a_notice(self):
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            lines = self.check(dispatch(), result("toolu_a", "Async agent launched successfully.", agent_id="a9"))
        self.assertEqual(lines, [])
        self.assertEqual(len(stderr.getvalue().splitlines()), 1)
        self.assertIn("the question gate skipped the reply check: ", stderr.getvalue())

    def test_the_answer_is_the_entry_that_repeats_the_question_or_the_only_one(self):
        two = reply({"id": "q1", "question": "Which layout do you want?", "verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"},
                    {"id": "q2", "question": "what does the requirement say the export\n does with EMPTY rows?", "verdict": "not in the sources"})
        self.assertEqual(self.check(dispatch(), result("toolu_a", two)), [])
        one = reply({"id": "q1", "verdict": "conflict"})
        self.assertEqual(self.check(dispatch(), result("toolu_a", one)), [CONFLICT_IN_REPLY])

    def test_a_reply_handed_back_as_a_tool_input_is_read(self):
        hand_back = assistant(tool_use("SubagentHandback", {"message": reply({"id": "q1", "verdict": "conflict"})}, "toolu_h"))
        lines = self.check(dispatch(), result("toolu_a", "Async agent launched successfully.", agent_id="a1"), a1=[hand_back])
        self.assertEqual(lines, [CONFLICT_IN_REPLY])

    def test_the_latest_dispatch_counts(self):
        answered = reply({"id": "q1", "verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"})
        open_question = reply({"id": "q1", "verdict": "not in the sources"})
        earlier, later = "2026-12-18T10:00:00.000Z", "2026-12-18T11:00:00.000Z"
        with self.subTest("two dispatches in one journal"):
            lines = self.check(dispatch("toolu_a", earlier), result("toolu_a", answered),
                               dispatch("toolu_b", later), result("toolu_b", open_question))
            self.assertEqual(lines, [])
        with self.subTest("the later dispatch read first"):
            lines = self.check(dispatch("toolu_b", later), result("toolu_b", open_question),
                               z9=[dispatch("toolu_a", earlier), result("toolu_a", answered)])
            self.assertEqual(lines, [])

    def test_a_record_that_says_answered_gets_one_settled_line(self):
        record = fact(answerer={"verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"})
        answered = reply({"id": "q1", "verdict": "answered", "quote": PASSAGE, "source": "docs/export.md"})
        lines = self.check(dispatch(), result("toolu_a", answered), record=record)
        self.assertEqual(codes(lines), {"SETTLED"})
        self.assertEqual(len(lines), 1)


class SourceMap(ProjectCase):
    def test_an_entry_no_search_covers_is_a_problem(self):
        source_map = [{"name": "tickets", "path": "tickets", "holds": "the open tickets"}]
        self.assertEqual(where(self.problems(EXAMPLE, source_map=source_map)), {("MAP", "sources")})

    def test_a_search_covers_an_entry_by_name_path_or_a_path_under_it(self):
        cases = {
            "by name": ("tracker export", {"name": "tracker export"}),
            "by path": ("docs", {"name": "documentation", "path": "docs"}),
            "under the path": ("docs/export.md", {"name": "documentation", "path": "docs"}),
            "under the path, absolute": (str(self.root / "docs" / "export.md"), {"name": "documentation", "path": "docs"}),
        }
        for name, (source, item) in cases.items():
            with self.subTest(name):
                record = fact({"source": source, "looked_for": "empty rows", "result": "not found"})
                self.assertEqual(self.problems(record, source_map=[item]), [])
        with self.subTest("a sibling that shares the prefix"):
            record = fact({"source": "docs2/x.md", "looked_for": "empty rows", "result": "not found"})
            self.assertIn(("MAP", "sources"), where(self.problems(record, source_map=[{"name": "documentation", "path": "docs"}])))

    def test_the_map_binds_fact_records_alone(self):
        self.assertEqual(self.problems(PERSON["consent"], source_map=[{"name": "tickets", "path": "tickets"}]), [])


class CheckCommand(ProjectCase):
    def test_exit_status_follows_the_outcome(self):
        holds = self.write("holds.json", EXAMPLE)
        result = run_script("check", str(holds), cwd=self.root)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (0, "", ""))
        result = run_script("check", str(self.write("fails.json", fact(kind="guess"))), cwd=self.root)
        self.assertEqual(result.returncode, 1)
        self.assertTrue(result.stdout.startswith("FORM: kind: "))
        unreadable = {
            "a missing record": ["check", str(self.root / "missing.json")],
            "a record that is not JSON": ["check", str(self.write("broken.json", "{not json"))],
            "a record that is a JSON array": ["check", str(self.write("array.json", [EXAMPLE]))],
            "a missing transcript": ["check", str(holds), "--transcript", str(self.root / "missing.jsonl")],
            "a map without sources": ["check", str(holds), "--sources", str(self.write("map.json", {"entries": []}))],
        }
        for name, args in unreadable.items():
            with self.subTest(name):
                result = run_script(*args, cwd=self.root)
                self.assertEqual((result.returncode, result.stdout), (2, ""))
                self.assertEqual(len(result.stderr.splitlines()), 1)

    def test_relative_sources_resolve_against_the_project_variable_then_the_working_directory(self):
        project, elsewhere = self.root / "project", self.root / "elsewhere"
        self.write("project/docs/export.md", "Empty rows are kept.")
        self.write("elsewhere/docs/export.md", PASSAGE)
        record = self.write("project/record.json", fact({"source": "docs/export.md", "looked_for": "rows", "result": "quote", "quote": PASSAGE}))
        result = run_script("check", str(record), cwd=elsewhere, CLAUDE_PROJECT_DIR=str(project))
        self.assertEqual(result.returncode, 1)
        self.assertIn("QUOTE: searches[0]: ", result.stdout)
        result = run_script("check", str(record), cwd=project)
        self.assertIn("QUOTE: searches[0]: ", result.stdout)
        result = run_script("check", str(record), cwd=elsewhere)
        self.assertEqual((result.returncode, result.stdout), (0, ""))


class Hook(HookCase):
    def test_a_card_whose_records_hold_passes_and_logs_each_question(self):
        self.record("a.json", PERSON["consent"])
        self.record("b.json", PERSON["action"])
        card = [f"The branch is ready. {PERSON['consent']['question']}", PERSON["action"]["question"]]
        result = self.hook(*card, agent_id="agent-7")
        self.assertEqual(result.returncode, 0, result.stderr)
        log = self.log()
        self.assertEqual([(e["question"], e["kind"], e["outcome"], e["problems"]) for e in log],
                         [(card[0], "consent", "passed", []), (card[1], "action", "passed", [])])
        for entry in log:
            self.assertEqual((entry["session"], entry["agent"]), ("s1", "agent-7"))
            self.assertRegex(entry["time"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+00:00$")

    def test_a_question_without_a_record_is_held_with_guidance(self):
        self.write(".claude/checking-before-asking/records/broken.json", "[1]")
        result = self.hook("Shall I delete the old exports?")
        self.assertEqual(result.returncode, 2)
        self.assertIn("no record in ", result.stderr)
        self.assertIn("broken.json", result.stderr)
        self.assertIn(f"{OPENING}\n{NO_RECORD}\n{CLOSING}\n", result.stderr)
        self.assertEqual([(e["kind"], e["outcome"]) for e in self.log()], [(None, "held")])
        self.assertNotIn("agent", self.log()[0])

    def test_the_newest_record_whose_question_stands_in_the_card_is_checked(self):
        record = dict(PERSON["consent"], question="may i  go AHEAD\n(consent)?")
        self.record("old.json", record, mtime_ns=1_000_000_000_000_000_000)
        card = f"The branch is ready. {PERSON['consent']['question']} It cannot be undone."
        self.assertEqual(self.hook(card).returncode, 0)
        self.record("new.json", {k: v for k, v in record.items() if k != "why_person"}, mtime_ns=1_000_000_000_000_000_001)
        result = self.hook(card)
        self.assertEqual(result.returncode, 2)
        self.assertIn("FORM: why_person: ", result.stderr)

    def test_one_held_question_holds_the_card_and_logs_the_other_as_waited(self):
        self.record("a.json", PERSON["consent"])
        result = self.hook(PERSON["consent"]["question"], "Shall I also tag the release?")
        self.assertEqual(result.returncode, 2)
        self.assertIn("question 2: Shall I also tag the release?", result.stderr)
        self.assertNotIn("question 1:", result.stderr)
        self.assertEqual([(e["question"], e["kind"], e["outcome"]) for e in self.log()],
                         [(PERSON["consent"]["question"], "consent", "waited"), ("Shall I also tag the release?", None, "held")])

    def test_the_hold_text_names_the_repair_of_each_code_present(self):
        for code, repair in REPAIR.items():
            with self.subTest(code=code):
                self.assertEqual(qg.hold_text({code}, False).splitlines(), [OPENING, repair, CLOSING])
        self.record("a.json", {k: v for k, v in PERSON["consent"].items() if k != "why_person"})
        status, stderr = self.hook_here("Shall I delete the old exports?", PERSON["consent"]["question"])
        self.assertEqual(status, 2)
        self.assertEqual(stderr.splitlines()[-4:], [OPENING, NO_RECORD, REPAIR["FORM"], CLOSING])

    def test_an_asked_before_record_passes_once_its_hold_is_logged(self):
        self.record("a.json", {k: v for k, v in PERSON["consent"].items() if k != "why_person"} | {"asked_before": True})
        self.assertEqual(self.hook(PERSON["consent"]["question"]).returncode, 2)
        result = self.hook(PERSON["consent"]["question"])
        self.assertEqual(result.returncode, 0, result.stderr)
        last = self.log()[-1]
        self.assertEqual(last["outcome"], "passed-asked-twice")
        self.assertIn(("FORM", "why_person"), where(last["problems"]))

    def test_the_hook_checks_against_the_payload_transcript_and_the_project_map(self):
        self.write("docs/export.md", PASSAGE)
        self.write(".claude/checking-before-asking/sources.json", {"sources": [{"name": "tickets", "path": "tickets"}]})
        self.record("a.json", EXAMPLE)
        result = self.hook(EXAMPLE["question"])
        self.assertEqual(result.returncode, 2)
        for code in ("TRANSCRIPT: searches[0]: ", "ANSWERER: answerer: ", "MAP: sources: "):
            self.assertIn(code, result.stderr)

    def test_an_unreadable_transcript_skips_its_check_with_a_notice(self):
        self.record("a.json", PERSON["consent"])
        missing = str(self.root / "missing.jsonl")
        result = self.hook(PERSON["consent"]["question"], transcript_path=missing)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(result.stderr.splitlines()), 1)
        self.assertIn("skipped the transcript check", result.stderr)
        self.record("a.json", {k: v for k, v in PERSON["consent"].items() if k != "why_person"})
        self.assertEqual(self.hook(PERSON["consent"]["question"], transcript_path=missing).returncode, 2)

    def test_a_failure_of_the_gate_lets_the_card_pass(self):
        cases = {"a payload that is not JSON": "{not json", "a payload without tool_input": json.dumps({"session_id": "s1", "cwd": str(self.root)})}
        for name, stdin in cases.items():
            with self.subTest(name):
                result = run_script("--hook", stdin=stdin, cwd=self.root)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(len(result.stderr.splitlines()), 1)
                self.assertIn("the question gate let the card pass: ", result.stderr)
        with self.subTest("a held card whose log path is a directory"):
            (self.root / ".claude/checking-before-asking/gate-log.jsonl").mkdir(parents=True)
            result = self.hook("Shall I delete the old exports?")
            self.assertEqual(result.returncode, 0)
            self.assertEqual(len(result.stderr.splitlines()), 1)
            self.assertIn("the question gate let the card pass: ", result.stderr)

    def test_the_project_variable_wins_over_the_payload_cwd(self):
        self.record("a.json", PERSON["consent"])
        other = self.root / "other"
        other.mkdir()
        result = self.hook(PERSON["consent"]["question"], workdir=other, env={"CLAUDE_PROJECT_DIR": str(self.root)}, cwd=str(other))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_the_gate_switch_at_zero_lets_a_card_without_a_record_pass(self):
        off = self.hook("May I push now?", env={qg.GATE_SWITCH: "0"})
        self.assertEqual(off.returncode, 0)
        self.assertIn("switched off", off.stderr)
        self.assertEqual(self.log(), [])
        for value in ("1", ""):
            with self.subTest(value=value):
                self.assertEqual(self.hook("May I push now?", env={qg.GATE_SWITCH: value}).returncode, 2)

    def test_plan_mode_lets_the_card_pass_with_a_notice_and_logs_it(self):
        result = self.hook("Shall I delete the old exports?", permission_mode="plan")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(result.stderr.splitlines()), 1)
        self.assertEqual([e["outcome"] for e in self.log()], ["passed-plan-mode"])
        self.assertEqual(self.hook("Shall I delete the old exports?", permission_mode="default").returncode, 2)


class HookStop(HookCase):
    QUESTION = "The exports are ready.\nShall I push the branch?"

    def stop(self, message: str, session: str = "s1", switch: str | None = "1", gate: str | None = None, **fields) -> subprocess.CompletedProcess:
        payload = {"session_id": session, "cwd": str(self.root), "hook_event_name": "Stop", "stop_hook_active": False,
                   "last_assistant_message": message, **fields}
        env = {} if switch is None else {qg.STOP_SWITCH: switch}
        if gate is not None:
            env[qg.GATE_SWITCH] = gate
        return run_script("--hook-stop", stdin=json.dumps(payload), cwd=self.root, **env)

    def assertBlocks(self, result: subprocess.CompletedProcess):
        self.assertEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout), {"decision": "block", "reason": qg.STOP_GUIDANCE})

    def assertPasses(self, result: subprocess.CompletedProcess):
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_the_gate_switch_at_zero_turns_the_stop_hook_off(self):
        self.assertPasses(self.stop(self.QUESTION, session="gate-off", gate="0"))
        self.assertBlocks(self.stop(self.QUESTION, session="gate-on", gate="1"))

    def test_a_final_question_without_a_record_is_blocked_once_per_session_and_message(self):
        self.assertBlocks(self.stop(self.QUESTION))
        self.assertPasses(self.stop(self.QUESTION))
        self.assertBlocks(self.stop(self.QUESTION, session="s2"))

    def test_the_stop_passes_when_off_active_recorded_or_no_question(self):
        self.assertPasses(self.stop(self.QUESTION, session="off", switch=None))
        self.assertPasses(self.stop(self.QUESTION, session="zero", switch="0"))
        self.assertPasses(self.stop(self.QUESTION, session="active", stop_hook_active=True))
        self.assertPasses(self.stop("Is the export right?\nI pushed the branch.", session="earlier"))
        self.assertBlocks(self.stop(self.QUESTION + "\n\n   \n", session="blank"))
        self.assertBlocks(self.stop("The exports are ready.\n**Shall I push the branch?**", session="bold"))
        self.record("a.json", dict(PERSON["consent"], question="Shall I push the branch?"))
        self.assertPasses(self.stop(self.QUESTION, session="recorded"))

    def test_any_failure_lets_the_stop_through(self):
        result = run_script("--hook-stop", stdin="{not json", cwd=self.root, **{qg.STOP_SWITCH: "1"})
        self.assertEqual((result.returncode, result.stdout), (0, ""))
        self.assertEqual(len(result.stderr.splitlines()), 1)
        self.write(".claude/checking-before-asking/stop", "a file where the directory belongs")
        result = self.stop(self.QUESTION)
        self.assertEqual((result.returncode, result.stdout), (0, ""))
        self.assertEqual(len(result.stderr.splitlines()), 1)


class Sample(ProjectCase):
    def log(self, *entries: dict):
        self.write(".claude/checking-before-asking/gate-log.jsonl", "".join(json.dumps(e) + "\n" for e in entries))

    def test_draws_the_ceiling_of_the_share_of_held_questions(self):
        held = [{"question": f"Question {n}?", "outcome": "held"} for n in range(15)]
        passed = [{"question": f"Passed {n}?", "outcome": "passed"} for n in range(30)]
        self.log(*held, *passed)
        for share, count in ((Fraction(1, 10), 2), (Fraction(1, 100), 1)):
            with self.subTest(share=share):
                drawn = qg.sample(self.root, share)
                self.assertEqual(len(drawn), count)
                self.assertEqual(len({e["question"] for e in drawn}), count)
                self.assertTrue(all(e in held for e in drawn))

    def test_a_question_held_twice_counts_once(self):
        self.log({"question": "Shall I push?", "outcome": "held"}, {"question": " shall I\npush? ", "outcome": "held"})
        self.assertEqual(qg.sample(self.root, Fraction(1)), [{"question": " shall I\npush? ", "outcome": "held"}])

    def test_no_log_prints_nothing_and_a_bad_share_exits_2(self):
        result = run_script("sample", "--dir", str(self.root))
        self.assertEqual((result.returncode, result.stdout), (0, ""))
        for share in ("0", "1.5"):
            with self.subTest(share=share):
                self.assertEqual(run_script("sample", "--share", share, "--dir", str(self.root)).returncode, 2)


class HookEntries(unittest.TestCase):
    def test_the_plugin_runs_the_gate_on_three_events_and_keeps_its_entries(self):
        hooks = json.loads((PLUGIN / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        script = '"${CLAUDE_PLUGIN_ROOT}"/skills/checking-before-asking/scripts/question_gate.py'
        self.assertTrue((PLUGIN / "skills/checking-before-asking/scripts/question_gate.py").is_file())
        expected = {"PreToolUse": f"python3 -I {script} --hook", "Stop": f"python3 -I {script} --hook-stop",
                    "SubagentStop": f"python3 -I {script} --hook-stop"}
        for event, command in expected.items():
            with self.subTest(event=event):
                entries = [h for group in hooks[event] for h in group["hooks"] if h["command"] == command]
                self.assertEqual(entries, [{"type": "command", "command": command, "timeout": 15}])
        gate = [g for g in hooks["PreToolUse"] if any(h["command"] == expected["PreToolUse"] for h in g["hooks"])]
        self.assertEqual(gate[0]["matcher"], "AskUserQuestion")
        handover = '"${CLAUDE_PLUGIN_ROOT}"/skills/handing-over-to-readers/scripts'
        self.assertEqual(hooks["PreToolUse"][0], {"matcher": "AskUserQuestion", "hooks": [
            {"type": "command", "command": f"python3 -I {handover}/check_question.py --hook", "timeout": 15}]})
        self.assertEqual(hooks["PostToolUse"], [{"matcher": "AskUserQuestion", "hooks": [
            {"type": "command", "command": f"python3 -I {handover}/records.py ledger capture --hook", "timeout": 15}]}])


if __name__ == "__main__":
    unittest.main()
