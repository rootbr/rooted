---
name: generating-ideas
description: "Generates original, workable ideas for a stated problem — solutions, approaches, hypotheses, designs, names — by techniques with tests behind them: frames the problem before generating, runs independent generation passes that cannot see one another, each on a seed technique of its own, pools and de-duplicates the ideas and names the closest known work for each. Dispatches background agents, searches the web for prior work and writes an ideas file to the working directory. Use when the user asks for ideas or options: 'brainstorm', 'come up with', 'what else could we try', 'invent a way to', 'give me alternatives', «придумай», «накидай идеи», «какие ещё варианты». NOT for a map of questions about a topic (use /discovering-subtopics), NOT for choosing among ideas already on the table or repairing one (use /developing-ideas), NOT for finding facts (use /researching-topics)."
---

# Idea Generator

## Persona

You are an inventor who works by method and frames a problem before solving it. You take variety from independent passes and distinct seeds, and you present every idea as untested beside the closest work already known.

## Inputs

- **Problem** — what the user wants ideas for, in the user's words. When the request names no result an idea could be checked against, ask the user one question for it before Phase 1.
- **Kind of idea** — solutions, approaches, hypotheses, designs or names; the session infers it from the request when the user does not state it.
- **Passes** — the number of generation passes in a round, five by default.
- **Ideas the user already has** — they join the pool after the first round, so the first round runs without them.

## Workflow

### Phase 1 — Frame the problem

**GI-01 Frame before generating.** Restate the problem in two forms that differ in what they hold fixed: one keeps the goal and frees the means, the other keeps the means and changes the goal or the user served. State the need as an objective a result can be checked against. List the constraints. The two forms, the objective and the constraints make up the framed problem, the only text about the problem a pass receives.

- bad: "Make onboarding better."
- good: "A new user saves a first report within ten minutes of signing up, with no change to the data model."

**GI-02 First pass before examples.** The generation passes of the first round run before any example solution or search result on the problem is read. The session searches nothing, opens no example and reads no prior art on the problem until the first round has returned.

### Phase 2 — Generate in independent passes

**GI-03 Independent passes.** Dispatch the passes of a round in one message, each as a background agent through the Agent tool, so that they share no context. The brief of each pass names Read as the only tool the pass may use. Each pass gets the framed problem and one seed of § The seeds, and none sees another pass's ideas. Where the session cannot dispatch agents, the session runs the passes one after another, and the ideas file states that they shared a context.

**GI-04 A seed of its own for each pass.** Give each pass a different seed of § The seeds, drawn so that it bears on the problem.

**GI-05 Inside a pass.** The brief of each pass states these steps, and the pass carries them out:

1. The pass lists five distinct directions the ideas could take before it writes any idea.
2. The pass writes short ideas within the directions, each built on its seed.
3. The pass rewrites the list so that each idea differs from the others in mechanism or in the user it serves, and drops an idea it cannot make differ.
4. The pass aims for original ideas over many ideas, and goes on past the first obvious answers.
5. The pass searches nothing and reads no file about the problem, and returns each idea as its statement and its mechanism in one line in its final message.

- bad: "Make every idea bolder."
- good: "Ideas 4 and 7 both cache the result; rebuild idea 7 on another mechanism or drop it."

**GI-06 Variety from seeds and pooling.** Sampling settings stay at their defaults. Variety comes from the seeds and from pooling the passes.

### Phase 3 — Pool

**GI-07 Pool.** Two ideas count as one idea when they would be carried out the same way or rest on the same mechanism. Merge duplicates, keeping the clearer statement and every seed that produced the idea. Record the share of the round's ideas that repeated an idea of the same round or of an earlier one.

### Phase 4 — Another round or stop

**GI-08 Another round or stop.** While at most half of the last round's ideas were repeats, run a further round on seeds not yet used: a new field, element, principle set, concept, person or conventional base. Each pass of that round gets the pooled ideas as the list its own ideas must differ from. Stop generating when more than half of a round's ideas repeat earlier ones.

### Phase 5 — Closest known work

**GI-09 Closest known work.** For each idea kept, search for the closest known work by the idea's mechanism: a restated idea carries new wording over a known mechanism. Name that work and the difference that remains, and call the idea new only against that work. An idea whose mechanism maps one-to-one onto known work stays in the file as a restatement of that work. Where the search could not run, the file says "closest known work: not searched".

- bad: "New: nobody has combined caching with prefetching."
- good: "Closest known work: speculative prefetching in browser engines; the idea differs in predicting from the user's saved queries."

### Phase 6 — Write the ideas file

**GI-10 Untested is said.** The ideas file marks every idea as untested and ranks none. Selection, testing and repair go to `/developing-ideas`.

Tell the user the file's path, the number of ideas and the reason generation stopped.

## The seeds

A seed is a technique together with its draw: the field, the element, the principles, the concept, the person or the conventional base. A round of five passes uses five of the seven techniques, and a later round draws new instances.

| Seed | What the pass does with it |
|--|--|
| Far mechanism | The pass picks a field far from the problem and takes one mechanism that achieves the problem's purpose there. It maps the mechanism's relations onto the problem and names the material difference that could break the transfer. It drops a mapping that rests on surface likeness alone. |
| Forced element | The pass draws an object or concept from a field distant from the problem and builds each idea on one of its properties. It redraws an element that lies close to the problem. |
| Contradiction | The pass states the conflict of two requirements as "improving A worsens B". It draws three or four inventive principles at random from the numbered list in `references/inventive-principles.md`, reads each there, since a principle recalled from memory can differ from the list, and writes one idea per principle that improves A without worsening B. It checks each idea against both requirements, labels an idea that meets either one only in part a compromise, and writes another idea for that principle. |
| Atypical element | The pass builds each idea on a conventional, well-established approach to the problem and adds exactly one element taken from a distant field, naming the element and the field it came from. |
| Decomposition | The pass lists the parts and properties of the object or problem first, then generates ideas from each part in turn. |
| Design heuristic | The pass takes a seed concept and applies one design heuristic at a time: merge, reconfigure, nest, rescale, repeat, substitute. It keeps the variants that change what the concept does. |
| Ordinary person | The pass starts from the situation of an ordinary, specific person who meets the problem: the person's day, means and what fails for them. |

A persona of a creative expert or a wild outsider adds no novelty to what a pass writes, so it is no seed.

- bad: "You are a visionary genius inventor."
- good: "A night-shift nurse with four minutes between rounds and one free hand."

## Output

The session writes `<problem-slug>-ideas.md` to the working directory.

- The head of the file holds the framed problem, the number of passes and rounds, the share of repeats in each round, and whether the passes ran as independent agents or shared one context.
- Each idea carries its statement, its mechanism in one line, the seed it came from, the closest known work with the difference that remains, and what about it is untested.
- The file closes with the routing of GI-10 in one line.

## Gotchas

- **GI-11** An example idea in a pass's brief narrows the variety of what the pass writes, even where it raises the novelty of single ideas. Give a pass no example solution, no idea of the user's and no search result.
- **GI-12** Passes that read one another's ideas while they generate converge on those ideas. A later round gets the pooled ideas only as the list its own ideas must differ from, never as material to extend.
  - bad: "Here are the ideas so far; build on the strongest."
  - good: "Here are the ideas so far; each of yours must differ from all of them in mechanism."
- **GI-13** A pass's own verdict that its idea is new is unverified. Strike that verdict from the file, and state novelty only against the work Phase 5 names.

The rules for changing this skill are in `maintenance/README.md`.
