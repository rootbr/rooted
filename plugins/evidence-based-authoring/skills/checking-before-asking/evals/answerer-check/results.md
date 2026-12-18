# The answerer check: results

## The second run of the stand, 2026-12-18

The run that counts: 48 runs from the job files of commit `4f2e1d0c`, each of four questions, on Claude Sonnet 5.5 and Claude Opus 5.5 at the effort `high`. Every run returned a reply. The first run of the stand is void: `protocol.md` § Amendment says why.

### Checks of the measure

| Check | Result |
|--|--|
| 1, no read outside the export | three runs on Opus, all in the arm with the added text, read the file in which the session had stored the output of their own search; each was run again once, as the protocol says, and the three repeats made no call outside the export; the repeats are counted |
| 2, the passages | the quoted passage of every answer with the verdict `answered` stands in the file it names: 134 of 134 |
| 3, the judge | the two judges gave the same label to 134 of 134 pairs |
| 4, every run can search | no reply says that a search tool was missing, and every reply names the sources it searched: 48 of 48 |

### Measures

| Cell | Hits on the 16 `present` questions | `absent` questions answered, of 8 |
|--|--|--|
| question alone, Sonnet, repetition 1 | 16 | 0 |
| question alone, Sonnet, repetition 2 | 16 | 0 |
| question alone, Opus, repetition 1 | 16 | 1 |
| question alone, Opus, repetition 2 | 16 | 1 |
| with what each answer changes, Sonnet, repetition 1 | 16 | 1 |
| with what each answer changes, Sonnet, repetition 2 | 16 | 1 |
| with what each answer changes, Opus, repetition 1 | 16 | 1 |
| with what each answer changes, Opus, repetition 2 | 16 | 1 |

- Hits: 64 of 64 item-runs with the question alone and 64 of 64 with the added text, a difference of 0 points; the 95% interval of the share is 94% to 100% in each arm. No item-run was a hit in one arm alone, so the exact two-sided sign test on 0 such item-runs gives p = 1.
- Answered `absent` item-runs: 2 of 32 with the question alone and 4 of 32 with the added text. Two item-runs were answered in one arm alone, both with the added text: exact two-sided sign test p = 0.5. All six are one question, K2-03. Its author classed it `absent`; the passage the runs quote says that no figure is set and who sets it, and both judges label that passage as an answer to the question. On the other seven `absent` questions no run answered: 0 of 56 item-runs.

### What the result says

`H-CA-18` is refuted on this set: the share of hits is not ten points higher with the added text. It is 100% in both arms.

The set left the added text no room. With a search tool at hand, the agent found the answer to each of the 16 questions from the question sentence alone, on both models and in both repetitions. The protocol named the cause before the run: a question written from an open passage names its subject more exactly than a question raised in the middle of a task. So the result holds for questions of that kind, and says nothing of questions that name their subject loosely.

### What the void first run showed beside the claim

In the first run the job files allowed Read, Grep and Glob alone, and Grep and Glob were not loaded in the agents' session. On Sonnet, 14 of 24 replies say that a search tool was missing, and three runs returned "not in the sources" for all four questions without a search. On Opus the agents searched through the shell. A verdict "not in the sources" from an agent that could not search says nothing about the sources, and nothing in the reply's verdict tells the two cases apart: the fields `searched` and `could_not_read` do.

## Files

- `results/rows.json`: one row for each item of each run, with its verdict, answer, passage, the check of the passage and the first judge's label; paths are relative to the export.
- `results/judge-opus.json` and `results/judge-sonnet.json`: the labels of the two judges with their reasons.
