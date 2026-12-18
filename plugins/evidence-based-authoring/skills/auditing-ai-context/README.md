# auditing-ai-context

Audit skill for Claude Code; paths in this file are relative to this directory. It checks what an agent reads — `CLAUDE.md`, `SKILL.md`, agent prompts, knowledge-base cards — and what an agent writes — a README, a design doc, code comments, a drafted answer — against a corpus of atomic rule cards, one sub-agent per card that applies to the target, and returns ranked patches it applies only after you approve them. Invoked for writing, it drafts against the same rules.

## Quickstart

```
/auditing-ai-context path/to/SKILL.md
/auditing-ai-context README.md
```

The audit needs the Workflow tool (Claude Code with dynamic workflows enabled); without it the skill dispatches one sub-agent per card itself and says so.

## Layout

This skill's instance of the repository `README.md` §Skill layout:

| Path | Who reads or runs it | When |
|--|--|--|
| `SKILL.md` | the session | on invocation, whole |
| `references/rule-cards/` | the card-indexer agent (frontmatter), one audit sub-agent per card that applies to the target | every audit |
| `references/kb-card-specification.md` | the session | auditing or writing a knowledge-base card |
| `references/gotchas.md` | the session | when a skill misbehaves or the audit workflow fails |
| `scripts/static-audit.py` | the session | the static pre-pass of every audit |
| `scripts/audit-workflow.js` | the Workflow tool | every audit |
| `scripts/trace_list.py`, `scripts/check_trace.py` | the session | the trace pass of an audit of a change that replaces a rule or a design: the first lists the sentences the change added with a cue of denial, contrast or history, the second settles the reviewers' verdicts on them |
| `../../agents/trace-reviewer.md` | the session, as a dispatched agent | the trace pass: three readings of each listed document |
| `maintenance/README.md` | a maintainer | before changing a card, a script, a sub-agent prompt or an eval |
| `maintenance/rule-cards-provenance.md` | a maintainer | adding a card or re-verifying its source |
| `maintenance/skill-provenance.md` | a maintainer | re-verifying a source behind `SKILL.md`, a gotcha or the KB card specification |
| `maintenance/pending-evidence.md` | a maintainer | registering a claim about the skill's own checks before its test, and recording the result |
| `maintenance/tests/` | a maintainer | after changing the static pre-pass, a script of the trace pass, the script that scores its test or the audit workflow |
| `maintenance/rule-cards-taxonomy.md` | a maintainer | adding a card or a facet value |
| `maintenance/maintenance-map.md` | a maintainer, a reviewer | decoding an anchor token, flipping a volatile dependency |
| `evals/` | a maintainer | a model upgrade, an edit judged against eval results, the test of a hypothesis of `maintenance/pending-evidence.md` |
