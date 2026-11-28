// Runs scripts/craft-review-workflow.js outside the Workflow tool, for test_craft_review_workflow.py.
//
// Usage: node craft_review_harness.mjs <craft-review-workflow.js> <scenario.json>
//
// The scenario is { args, answers: { <label>: [answer, ...] }, defaults: { <key>: answer },
// unregistered_types: [type, ...], empty_slots: [n, ...], pipeline_empty_slots: [n, ...],
// rejected_thunks_as_empty: bool, concurrency: n }.
// The stub of agent() rejects a call whose agentType unregistered_types lists with the runtime's
// "agent type '<type>' not found"; it answers every other call with the next answer queued under
// its label, or, once that queue is empty, with the default named by the first key its schema
// requires (findings, verdict, refuted, ruling). An answer { "reject": "<message>" } makes the call
// reject with that message.
// parallel(thunks) and pipeline(items, ...stages) run at most `concurrency` items at a time (all
// at once without the key) and hand back a JSON copy at every boundary: a thunk's result, a
// stage's output on its way to the next stage, and each final value. They return null at each
// position empty_slots or pipeline_empty_slots names; a thunk or stage that rejects rejects the
// call itself, or, with rejected_thunks_as_empty, leaves null at its position.
// Prints one JSON object on stdout:
//   { result, error, calls: [{ label, prompt, options }], logs, phases, unused }
// `result` is the script's returned value, `error` the message it threw, `options` the options
// of the call without its schema, and `unused` the answers no call consumed.
import { readFileSync } from 'node:fs'

const [workflowPath, scenarioPath] = process.argv.slice(2)
if (!workflowPath || !scenarioPath) {
  console.error('usage: node craft_review_harness.mjs <craft-review-workflow.js> <scenario.json>')
  process.exit(2)
}
const source = readFileSync(workflowPath, 'utf8')
const scenario = JSON.parse(readFileSync(scenarioPath, 'utf8'))

// The Workflow tool runs the script as a module body with top-level await and return; an
// async function body accepts both once the one export statement is a plain declaration.
const META_EXPORT = /^export const meta\b/m
if (!META_EXPORT.test(source)) {
  console.error(`${workflowPath}: no "export const meta" statement to turn into a declaration`)
  process.exit(2)
}
const body = source.replace(META_EXPORT, 'const meta')

const queues = new Map(Object.entries(scenario.answers || {}).map(([label, answers]) => [label, [...answers]]))
const defaults = scenario.defaults || {}
const unregistered = new Set(scenario.unregistered_types || [])
const calls = []
const logs = []
const phases = []

function nextAnswer(label, schema) {
  const queue = queues.get(label)
  if (queue && queue.length) return queue.shift()
  const key = schema && Array.isArray(schema.required) ? schema.required[0] : undefined
  if (!(key in defaults)) throw new Error(`harness: no answer queued for "${label}" and no default for a schema requiring "${key}"`)
  return defaults[key]
}

async function agent(prompt, opts) {
  const { schema, ...options } = opts
  calls.push({ label: opts.label, prompt, options })
  if (options.agentType && unregistered.has(options.agentType)) throw new Error(`agent type '${options.agentType}' not found`)
  const answer = nextAnswer(opts.label, schema)
  if (answer && typeof answer === 'object' && 'reject' in answer) throw new Error(answer.reject)
  return answer
}

// The runtime returns a value through its journal: a copy, never the object itself.
function journalCopy(value) {
  return value === undefined ? null : JSON.parse(JSON.stringify(value))
}

// Runs work(item, position) for every item, at most `concurrency` at a time, keeping positions.
async function runBounded(items, work) {
  const limit = Number.isInteger(scenario.concurrency) && scenario.concurrency > 0 ? scenario.concurrency : items.length || 1
  const settled = new Array(items.length)
  let next = 0
  async function lane() {
    while (next < items.length) {
      const position = next++
      try {
        settled[position] = { status: 'fulfilled', value: await work(items[position], position) }
      } catch (reason) {
        settled[position] = { status: 'rejected', reason }
      }
    }
  }
  await Promise.all(Array.from({ length: Math.min(limit, items.length) }, lane))
  return settled.map(outcome => {
    if (outcome.status === 'fulfilled') return outcome.value
    if (scenario.rejected_thunks_as_empty) return null
    throw outcome.reason
  })
}

const emptySlots = new Set(scenario.empty_slots || [])
async function parallel(thunks) {
  const values = await runBounded(thunks, thunk => thunk())
  return values.map((value, position) => (emptySlots.has(position) ? null : journalCopy(value)))
}

const pipelineEmptySlots = new Set(scenario.pipeline_empty_slots || [])
async function pipeline(items, ...stages) {
  const values = await runBounded(items, async item => {
    let value = journalCopy(item)
    for (const stage of stages) value = journalCopy(await stage(value))
    return value
  })
  return values.map((value, position) => (pipelineEmptySlots.has(position) ? null : value))
}

const phase = title => { phases.push(title) }
const log = text => { logs.push(text) }

const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const run = new AsyncFunction('args', 'agent', 'parallel', 'pipeline', 'phase', 'log', body)
let result = null
let error = null
try {
  result = await run(scenario.args, agent, parallel, pipeline, phase, log)
} catch (thrown) {
  error = (thrown && thrown.message) || String(thrown)
}
const unused = Object.fromEntries([...queues].filter(([, queue]) => queue.length))
process.stdout.write(`${JSON.stringify({ result, error, calls, logs, phases, unused })}\n`)
