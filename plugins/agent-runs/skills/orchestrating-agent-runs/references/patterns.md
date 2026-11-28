# Code shapes

Each shape below is the code of the rules its first line names, which stand in `references/design.md`, `references/restart.md` and `references/handover.md`.

## Executor with a fallback

The code of X-08: a wrapper calls the custom agent type that the step's phase selects, runs the step on the default agent when the session lacks that type, logs the fallback once and sends the type's later calls straight to the default.

```js
const MODEL = 'opus'   // the run's model; the reader sets it
const TYPES = { judging: 'agent-runs:brief-judge', executing: 'agent-runs:brief-worker' }
const JUDGED = new Set(['Extract', 'Verify', 'Recheck'])
const TYPE_MISSING = /agent type\b.*\bnot found/i
const missing = new Set()
async function spawn(prompt, opts) {
  const type = TYPES[JUDGED.has(opts.phase) ? 'judging' : 'executing']
  if (missing.has(type)) return agent(prompt, opts)
  try {
    return await agent(prompt, { ...opts, agentType: type })
  } catch (e) {
    if (!TYPE_MISSING.test(String((e && e.message) || e))) throw e
    log(`agent type ${type} is not registered in this session — the default agent runs instead`)
    missing.add(type)
    return agent(prompt, opts)
  }
}
```

The text of this error has no documented form, so a run that relies on the fallback checks the pattern once against a real failure of an unregistered type. The wrapper throws any other error again, because a fallback on an unrelated failure would hide it.

## Effort per step

The code of X-02, X-04 and X-15: the launch checks every effort argument, a judging step takes the run's effort, an executing step one level below it, and a batch drawn from one kind of source takes the lower level a pilot cleared for it.

```js
const LEVELS = ['low', 'medium', 'high', 'xhigh']
for (const name of ['effort', 'effort_extract', 'effort_cards']) {
  if (args[name] !== undefined && !LEVELS.includes(args[name])) throw new Error(`args.${name}: low, medium, high or xhigh — xhigh is the top level in use`)
}
const EFFORT = args.effort || 'xhigh'
const BELOW = LEVELS[Math.max(0, LEVELS.indexOf(EFFORT) - 1)]
const EFFORTS = {
  window: BELOW, trace: BELOW, final: BELOW, zone: BELOW,                                         // executing a finished brief
  extract: args.effort_extract || EFFORT, synthesis: EFFORT, reconcile: EFFORT,
  verify: EFFORT, arbiter: EFFORT, cards: args.effort_cards || EFFORT,                          // judgement
}
const ONE_SOURCE = 'high'   // cleared by a pilot for batches drawn from one kind of source
const extractEffort = batch => {
  if (args.effort_extract) return args.effort_extract
  const sources = batch && batch.sources
  const oneSource = Array.isArray(sources) && sources.length > 0 && sources.every(s => s === 'tracker')
  return oneSource && LEVELS.indexOf(ONE_SOURCE) < LEVELS.indexOf(EFFORTS.extract) ? ONE_SOURCE : EFFORTS.extract
}
```

The launch check refuses the level `max`. A batch's effort follows its content, read from the receipt of the step that built the batch, and stays at or below the level the launch set.

## A step that works from a brief

The code of B-02, B-06 and B-09: the prompt names the command that writes the brief as a file and the receipt shape, and the agent's last call is the command that validates and records its result.

```js
const READ_WHOLE = 'read it whole (Read; in parts with an offset when it is longer than 2000 lines or Read refuses its size) and do exactly what it says, within its budget'
const prompt = z => [
  PROJECT_LINE, BOUNDARY_LINE,
  `## Step "Apply": zone ${z.n}`,
  `Run \`cd ${ROOT} && ${TOOL} brief ${RUN} --apply ${z.n}\`: it writes the brief with the present text of every target and prints its path. The brief: ${READ_WHOLE}. Your last call is \`${TOOL} apply record …\`, as the brief says.`,
  'Return the receipt in the brief\'s form.',
].join('\n\n')
const RECEIPT = { type: 'object', properties: {
  record: { type: 'string', description: 'the output of apply record, whole' },
  applied: { type: 'array', items: { type: 'string' } },
  skipped: { type: 'array', items: { type: 'object', properties: { id: { type: 'string' }, why: { type: 'string' } }, required: ['id', 'why'] } },
}, required: ['record', 'applied', 'skipped'] }
```

The brief itself, written by the project's script, has this layout:

```
## Task and budget        what to produce; at most N tool calls: read this file, write, check, fix
## Rules                  only the rule sections this step applies
## Conventions            what a reader of the project's instruction files would know and the verdict depends on
## Data                   the units or target texts, inline; the index to link to
## Lookups                one command per registry, reading by record
## Write                  the one command that validates and records the result; what its errors mean
## Receipt                the JSON the agent returns
```

Everything the step needs beyond the prompt lies in the brief file, so the prompt stays the same across zones but for the zone's number.

## Reading line for an agent that reads code

The code of B-05: one line of the prompt tells an agent that reads code to fetch several places in each turn of tool use.

```js
const READS = 'Every tool call re-pays your whole context: put independent reads and greps into one call, read a file once, and stop searching when the places are found.'
```

## Skeptic pack

The code of F-02, F-04 and F-05: one agent checks a pack of claims under both lenses, each claim is settled from its two lens verdicts, and an arbiter runs only on a claim that a lens refuted.

```js
const PACK_SIZE = 6
const LENS_KEYS = ['code', 'records']
async function settle(claim, entry) {
  const live = entry ? LENS_KEYS.map(k => entry[k] && { lens: k, ...entry[k] }).filter(Boolean) : []
  const against = live.filter(v => v.verdict !== 'stands')
  const refuted = against.filter(v => v.verdict === 'refuted')
  if (refuted.length) {
    const ruling = await spawn(arbiterPrompt(claim, against), { label: `${claim.id} · arbiter`, phase: 'Verify', model: MODEL, effort: EFFORTS.arbiter, schema: RULING })
    if (!ruling) return { id: claim.id, status: 'disputed' }                     // no arbiter answer is not a verdict
    return { id: claim.id, status: { upheld: 'stands', narrowed: 'narrowed', refuted: 'refuted', uncertain: 'disputed' }[ruling.ruling] }
  }
  if (against.length) return { id: claim.id, status: 'narrowed' }
  return { id: claim.id, status: live.length < LENS_KEYS.length ? 'unchecked' : 'stands' }   // a missing lens leaves the claim unchecked
}
async function checkClaims(claims) {
  const packs = Array.from({ length: Math.ceil(claims.length / PACK_SIZE) }, (_, i) => claims.slice(i * PACK_SIZE, (i + 1) * PACK_SIZE))
  const settled = await parallel(packs.map((pack, i) => async () => {
    const answer = await spawn(packPrompt(i + 1, pack), { label: `verify pack ${i + 1}`, phase: 'Verify', model: MODEL, effort: EFFORTS.verify, schema: PACK_VERDICTS })
    const byId = new Map((answer ? answer.verdicts : []).map(v => [v.id, v]))
    return parallel(pack.map(claim => () => settle(claim, byId.get(claim.id))))
  }))
  return settled.filter(Boolean).flat().filter(Boolean)
}
// packPrompt carries two rules: a coverage limit you name in your reason makes the verdict partial;
// a rejection is checked against the live state — the current branches and the running environments — and a live remainder narrows it.
```

A narrowed claim needs no arbiter. A low-stakes verdict takes the same shape with a single skeptic that holds both lenses.

## Blind verifier, one fix, recheck of closures

The code of G-05 and G-12: the verifier gets the decision and the baseline and judges the change under three lenses, one fix round follows, and a recheck looks only at the closures.

```js
const PROJECT_WORKER = 'project-worker'   // an agent type that loads the project's instruction files; the reader sets it
const worker = (prompt, opts) => agent(prompt, { ...opts, agentType: PROJECT_WORKER, model: MODEL, effort: WORKER_EFFORT })
const verify = (prompt, opts) => spawn(prompt, { ...opts, model: MODEL, effort: 'xhigh', schema: FINDINGS })
// VERIFIER asks for findings under three lenses — completeness, meaning kept, rules — each anchored in a quoted line.
let report = await worker(task, { label: 'apply decision', phase: 'Apply' })
const first = await verify([VERIFIER, baseline, task].join('\n\n'), { label: 'verify', phase: 'Verify' })
if (!first) return { report, complete: null, verified: false }
const blocking = first.issues.filter(i => i.severity !== 'minor')
if (!blocking.length) return { report, complete: true, open_issues: first.issues, verified: true }
report = await worker([task, 'Close every critical and major finding:', list(first.issues)].join('\n\n'), { label: 'fix', phase: 'Fix' })
const second = await verify([RECHECK, list(first.issues), String(report)].join('\n\n'), { label: 'recheck', phase: 'Recheck' })
const open = second ? second.issues : first.issues
return { report, complete: second ? !open.some(i => i.severity !== 'minor') : null, open_issues: open, verified: !!second }
```

The first verification reads the decision and the baseline alone, so the worker's claims cannot steer it; the recheck reads the findings and the fix report. The fix runs on the worker's own type and effort, because a finding may point outside any brief. A verifier that returned nothing leaves the change unverified: the result carries `verified: false` and `complete: null`, while `complete: false` marks a change whose recheck left a critical or major finding open.

## Waves for writes that may collide

The code of P-06: a script groups targets into zones by file and orders the zones into waves so that no two zones of a wave write the same file, and the workflow runs a wave in parallel and the waves in sequence.

```js
for (const [i, wave] of plan.waves.entries()) {
  log(`wave ${i + 1} of ${plan.waves.length}: zones ${wave.join(', ')}`)
  const got = await parallel(wave.map(n => () => spawn(prompt(zones.get(n)), { label: `zone ${n}`, phase: 'Apply', model: MODEL, effort: EFFORTS.zone, schema: RECEIPT })))
  wave.forEach((n, k) => receipts.set(n, got[k] || null))
}
```

The waves come from a script, because two agents that edit one file in parallel can each overwrite the other's edit without an error.

## Restart from what lies on disk

The code of R-01: a command prints what of a run is already done, the workflow takes it as `args` and skips those items.

```js
const done = new Map(Object.entries(args.done || {}))   // step -> {result_file, short facts}
async function step(name, run) {
  if (done.has(name)) { log(`${name}: done, ${done.get(name).result_file}`); return done.get(name) }
  return run()
}
```

The skip holds only for a step whose agent wrote its result to a file before it reported.

## A same-role retry for a model with a limit of its own

The code of X-07: when the agent of a role fails or returns nothing on a model with a usage limit of its own, the wrapper retries the role once, with the same prompt, on a model outside that limit.

```js
const FALLBACK_MODEL = 'opus'   // a model outside the primary's usage limit; the reader sets it
async function retried(prompt, opts, primary, fallback = FALLBACK_MODEL) {
  const first = await agent(prompt, { ...opts, model: primary }).catch(() => null)
  if (first || !fallback || fallback === primary) return first
  log(`${opts.label}: no answer on ${primary} — retried on ${fallback}`)
  return agent(prompt, { ...opts, label: `${opts.label} · fallback`, model: fallback, effort: 'xhigh' }).catch(() => null)
}
```

The retry runs at the top effort level in use, since it stands in for the role's own model. A second `null` is returned as it is, and the caller treats it as an item not done.

## Continue a cut run from its journal

The code of L-13: the orchestrator continues a cut unit in a new session from the finished results of its workflow journal, which a script maps to `args.done` for a continuation script.

```sh
python3 <skill-dir>/scripts/journal_done.py <run-dir>/journals/<unit>.journal.jsonl.gz --drop-strings --wrap done > done.json
```

The layout of a workflow journal is internal to Claude Code and may differ in another release. The script exits with status 2 on a journal it cannot read. Results written to disk by R-01 stay the first source of a continuation.
