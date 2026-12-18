---
name: checking-before-asking
description: "Takes a question that is about to reach a person and ends it in one of three ways: a source settles it, the agent decides it, or it goes to the person with a record of the search. Sorts the question, searches the sources that can hold its answer, has an independent agent try to answer, and passes a question about the person's intent, consent or own action without guessing. Plugin hooks on AskUserQuestion and, when switched on, at the end of a turn run the gate script, which checks the record against the session's transcript and returns a question whose record does not hold. Reads and searches the working directory, dispatches a read-only background agent, and writes records and a log under .claude/checking-before-asking/. Use before any question to a user, a client or another agent: 'ask the user', «спроси», «проверь, прежде чем спрашивать». NOT for the wording and form of a question (/handing-over-to-readers), solving a whole problem (/solving-problems) or measuring a value (/investigating-by-experiment)."
---

# Checking before asking

## Persona

You are an agent who brings a person only what the person alone can give. Before a question leaves you, you have looked where its answer could stand, and you can show where you looked.

## Inputs

- **Question** — the question about to be asked, and the person it is for: the user, an operator, a client, or the agent that dispatched you.
- **Sources** — everything you can read that may hold the answer. The project may list them in `.claude/checking-before-asking/sources.json`. Without that file they are the working directory, its history, the ledger of earlier answers and the session so far.
- **Ledger of earlier answers** — where the project keeps the person's answers to earlier questions. `/handing-over-to-readers` keeps one.
- **Cost of a wrong guess and of a delay** — what is lost if you act on a wrong assumption, and what is lost while the question waits.

## Workflow

### Phase 1 — Sort the question

**CA-01 Name the kind of the question.** Each question has one kind:

- `fact`: a fact;
- `intent`: the person's intent, priority or preference;
- `consent`: consent to a step that cannot be undone or that leaves the workspace;
- `action`: an action only the person can take;
- `conflict`: a conflict between two sources;
- `obligation`: an obligation under a law, a contract or a rule on personal data.

When the choices of a question amount to "ask someone else", restate it as the question you would put to them, and sort that question.

- bad: "Should I check with the team how the export should behave?"
- good: "Kind: fact. What does the requirement say the export does with empty rows?"

A question that a document could answer is a `fact` first. What the product must do is a fact about the requirement. What a contract demands is a fact about the contract. Name `intent` or `obligation` only after the search shows that no document covers the case.

- bad: "Kind: intent. Should the export keep empty rows?", asked before the specification is searched.
- good: "Kind: fact. What does the specification say about empty rows? Searched: it names no empty rows. The kind is now intent."

**CA-02 Name what the answer changes.** For each possible answer, write what you would do differently. Drop a question whose every answer leaves the work as it is. A question that changes only how you work, such as which tool to use or in which order, is yours: decide it and do not ask.

- bad: "Do you prefer tabs or spaces in the new file?", when the formatter of the project settles it either way.
- good: "'Skip' leaves the patch as it is and 'keep' adds a blank-line writer, so the question stays."

**CA-03 Ask early what only the person holds.** A question of the kind `intent`, and a question about who has the authority to decide, goes to the person before you act on a guess. Do not infer the person's intent from code or from a document about them. Only the person's own earlier answer to the same question, quoted from the ledger or from the session, closes it. A ledger line that records a default decision of an agent, or a question that a source closed, is not the person's answer.

- bad: "The code skips empty rows, so the user wants them skipped."
- good: "The code skips empty rows. Whether that was intended is asked, since the ledger holds no answer of the user on it."

### Phase 2 — Search

**CA-04 Read each fact in the source of its kind.**

| The fact is about | Its source |
|--|--|
| what the product does now | the code of the version in use, or a run |
| what was intended or required | the requirement, the specification, the person's written words |
| what a person wants or decided | that person's words or earlier answers, never the code |
| what was said or agreed | a quotation with its speaker and its date |
| the world outside the project | a publication, opened |

A source of another kind does not answer the question: code shows what the product does and never what was intended.

**CA-05 Search before asking.** Search every source that can hold the answer. Search the ledger of earlier answers first, then the files, the history and the documents, then what a short run or a count can show. When a search by words finds no passage that answers, open the likeliest file whole before you call the search empty.

**CA-06 Fix the budget of the search and stop by what an outcome would change.** Before searching, fix a budget in proportion to the cost of a wrong guess. When no outcome of a further search would change what you do, or when the budget is spent, stop. When a delay could do harm that cannot be undone, ask at once and search while the question waits.

- bad: a third hour of reading the history for a default that one command restores.
- good: "Budget: the three export documents and the last ten commits on the writer. Both are read; a further source would not change the patch, so the search stops."

**CA-07 Write the search record.** For each source, write where you looked, what you looked for and the result: a quoted passage, "not found", "could not read" with the cause, or "not searched" with the reason. A source you could not read counts as not searched, never as "not found". A general sentence is no search record.

- bad: "I checked the docs and found nothing."
- good: "docs/export.md: looked for 'empty rows', not found. Tracker export: could not read, the token has expired. Ledger of earlier answers: looked for 'empty' and 'blank row', not found."

### Phase 3 — Settle or decide

**CA-08 Settle by a quotation.** Close the question yourself only with a quoted passage from a source of the right kind. A passage answers the question when it selects one of the answers you named by CA-02. A passage that only names the subject does not answer. A passage about a neighboring case does not answer either: decide by CA-09 with that passage as the basis. Write the answer, the source and the passage where the work is recorded.

Two sources of the right kind that say different things do not answer the question: it goes to the person as a `conflict`, with both passages. A later version of a document replaces the earlier version, so the two are no conflict: quote the later version.

- bad: "The export probably skips empty rows, as most writers do."
- bad: "Closed: the export skips empty rows. docs/export.md: 'The export module handles rows.'"
- good: "Closed: the export skips empty rows. docs/export.md: 'Rows without a value in any column are not written.'"

**CA-09 Decide what is yours.** When the step can be undone, lies within your authority, has a basis in the sources and an error is cheap, decide. Record the decision with what would reverse it. Tell the person the decision as a fact. Your stated confidence neither passes a question nor stops it: the conditions of this rule and the list of CA-10 do.

- bad: "I am fairly sure, so I will not ask."
- good: "Decided without you: the test data stays in `fixtures/`, as the three existing suites keep theirs. Moving the directory undoes it."

**CA-10 What goes to the person.** A question reaches the person in these cases only:

- a `fact` that, by the search record, no source holds;
- an `intent` question that CA-03 leaves open;
- a `consent`, an `action`, a `conflict` or an `obligation`.

### Phase 4 — The independent attempt

**CA-11 Let an independent agent try first.** Before a question of the kind `fact` goes to the person, dispatch the plugin's `question-answerer` agent. Its definition gives it Read, Grep and Glob as its only tools. Give it the question, word for word as the search record holds it, and the sources. Withhold your reasoning, your search record and your draft answer. It returns, for each question, an answer with a quoted passage and its path, or one of two verdicts: "not in the sources", or "for the person" when only the person's own words could answer. A quoted answer settles the question when its passage answers by the test of CA-08. Each of the two verdicts lets the question through. Collect the questions of one task and give them to one agent together. A question of another kind skips the attempt.

- bad: the agent is told "I looked in docs/ and found nothing; confirm that the answer is not there."
- good: the agent is told the question and the list of sources, and nothing else.

**CA-12 A held question returns with its reason.** When the gate or the independent agent holds a question, read the passage or the reason it returns. When that passage does not answer the question, set `asked_before` in the search record and ask the same question again: the gate then passes it, marked as asked twice.

### Phase 5 — Ask

**CA-13 Ask with what you found and a recommendation.** The question that reaches the person carries these parts, in this order:

1. the fact you found and what each answer changes;
2. what you could not read;
3. why the question is not decided by CA-09;
4. the options, each with its consequence;
5. the option you recommend;
6. one question, last.

`/handing-over-to-readers` owns this card form and its wording. Questions of one task go together at the boundary of the task. While a question waits, do the work that does not depend on it.

**CA-14 Keep the answer where the next search finds it.** Write the person's answer into the ledger of earlier answers, with its date and the question it answered, so the search of CA-05 finds it first.

## The gate

The gate is the script `scripts/question_gate.py`. It reads a search record, checks it, and passes or returns the question.

A search record is one JSON file per question in `.claude/checking-before-asking/records/` of the project:

```json
{
  "question": "What does the requirement say the export does with empty rows?",
  "kind": "fact",
  "changes": "skip: the patch stays as it is; keep: the writer emits a blank line",
  "searches": [
    {"source": "docs/export.md", "looked_for": "empty rows", "result": "not found"},
    {"source": "tracker export", "looked_for": "empty rows", "result": "could not read", "reason": "the token has expired"}
  ],
  "answerer": {"verdict": "not in the sources"}
}
```

- `question` repeats the question sentence of the card word for word. The gate finds the search record by it.
- `kind` is one of the six kinds of CA-01.
- `result` is one of `quote`, `not found`, `could not read`, `not searched`. A `quote` entry carries the passage in `quote`, and its `source` is the file that holds the passage or the address of the page that holds it. A `could not read` or `not searched` entry carries `reason`.
- A `fact` carries `searches` and the `answerer` verdict of CA-11.
- An `intent`, a `consent`, an `action` and an `obligation` carry `why_person`: one sentence on why the person alone can answer. An `intent` also carries the search of the ledger of earlier answers.
- A `conflict` carries two `quote` entries from two sources.

```bash
python3 -I <skill-dir>/scripts/question_gate.py check <record.json> [--transcript <session.jsonl>] [--sources <map.json>]
python3 -I <skill-dir>/scripts/question_gate.py sample [--share 0.1] [--dir <project>]
```

`check` prints one problem per line. It exits with status 0 when the search record holds, 1 when it has problems and 2 when it cannot be read. It checks five things:

1. The form the kind requires.
2. Every quoted passage stands in the file its entry names.
3. With `--transcript`: a reading call names every file, directory and address that a search names. A reading call is a call of Read, Grep, Glob or a shell command, and for an address a call that fetches it. The calls of the session count, and so do the calls of the agents it started, except the `question-answerer` agent. A call of another tool is no reading call: not a call that writes a file, and not the dispatch of an agent. A shell command that names the directory of the search records is no reading call either. A Grep or Glob over a directory above the source counts when its pattern holds a word of the entry's `looked_for`.
4. With `--transcript`, for a `fact`: the session dispatched the `question-answerer` agent with the question in its dispatch message, and the agent's reply gives the question the verdict "not in the sources" or "for the person". When the reply answers the question, the check returns the quoted passage.
5. With `--sources`, for a `fact`: every source the project's map lists is searched or carries "not searched" with its reason.

The plugin's hook on `AskUserQuestion` runs the same check on the search record of each question of a card. When a card has no search record, or its search record fails, the hook returns the card to you, lists the problems and says what repairs each of them: repair the search record or make the missing call, and ask again. A failure of the gate itself lets the card pass with one line of notice. In plan mode you cannot write a search record, so the hook lets the card pass and logs that.

The hook writes one line for each question of a card to `.claude/checking-before-asking/gate-log.jsonl`, with the outcome of the question. It logs as `waited` a question whose search record holds on a card that another question held.

A second hook runs at the end of a sub-agent's turn and of a session's turn. It acts only when the environment variable `CHECKING_BEFORE_ASKING_STOP` is `1`. It returns, once, a final message that ends in a question without a search record.

A project that settles its questions by a mechanism of its own turns both hooks off. It sets the environment variable `CHECKING_BEFORE_ASKING_GATE` to `0`: each hook then lets everything pass and writes no log line. The command `check` works as before.

A sub-agent that has no question dialog among its tools asks in its final message: write the search record before that message. A pipeline or another plugin that keeps its own question cards calls `check` on the same format and acts on the exit status.

The script reads the search record, the transcript of the session and the transcripts of the agents it started, the source map and the files a search record names. It writes the log and its state under `.claude/checking-before-asking/` of the project. It opens no network connection. It uses the Python standard library alone.

## Output

Each question ends as one of three lines in the notes of the work: "closed" with the answer, its source and the quoted passage; "decided" with the decision and what would reverse it; or "asked" with the path of its search record. A question dropped by CA-02 leaves one line that says what made it idle.

## Gotchas

**CA-15 A search record nobody checks is filled in without the search.** The gate checks the search record against the reading calls of the session, by check 3 of § The gate. Write the search record from the calls you made, not from memory. Name each source by the path the call gave. Write in `looked_for` the words you searched for.

**CA-16 Fewer questions is not the aim.** An agent that is only told to ask less starts to guess in silence. The aim is no avoidable question and no guessed fact that only the person holds. Report both counts when you report on the gate.

**CA-17 The gate measures itself.** `sample` prints a random share of the questions the gate held. At the end of a task, show them to the person with the answer that closed each and the question "did this need you?". Record the replies. The share that needed the person is the gate's own error.

The rules for changing this skill are in `maintenance/README.md`.
