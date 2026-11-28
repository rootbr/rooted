// Runs scripts/audit-workflow.js outside the Workflow tool, for test_audit_workflow.py.
//
// Usage: node audit_workflow_harness.mjs <audit-workflow.js> <scenario.json>
//
// The scenario is { args, index, answers: { <label>: [answer, ...] }, empty_slots: [n, ...],
// rejected_thunks_as_empty: bool }. The stub of agent() answers the call labelled
// "index-cards" with `index` and every other call with the next answer queued under its
// label, or with { patches: [] } once that queue is empty; an answer { "reject": "<message>" }
// makes the call reject with that message. parallel() runs every thunk at once and returns
// a JSON copy of each result, null at each position empty_slots names; a thunk that rejects
// rejects parallel() itself, or, with rejected_thunks_as_empty, leaves null at its position.
// Prints one JSON object on stdout:
//   { result, error, calls: [{ label, prompt, options }], logs, phases, unused }
// `result` is the script's returned value, `error` the message it threw, `options` the
// options of the call without its schema, and `unused` the answers no call consumed.
import { readFileSync } from 'node:fs'

const [workflowPath, scenarioPath] = process.argv.slice(2)
if (!workflowPath || !scenarioPath) {
  console.error('usage: node audit_workflow_harness.mjs <audit-workflow.js> <scenario.json>')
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
const calls = []
const logs = []
const phases = []

function nextAnswer(label) {
  const queue = queues.get(label)
  return queue && queue.length ? queue.shift() : { patches: [] }
}

async function agent(prompt, opts) {
  const { schema, ...options } = opts
  calls.push({ label: opts.label, prompt, options })
  const answer = opts.label === 'index-cards' ? scenario.index : nextAnswer(opts.label)
  if (answer && typeof answer === 'object' && 'reject' in answer) throw new Error(answer.reject)
  return answer
}
const emptySlots = new Set(scenario.empty_slots || [])
async function parallel(thunks) {
  const started = thunks.map(thunk => thunk())
  const settled = scenario.rejected_thunks_as_empty
    ? (await Promise.allSettled(started)).map(outcome => (outcome.status === 'fulfilled' ? outcome.value : null))
    : await Promise.all(started)
  return settled.map((value, position) => (emptySlots.has(position) ? null : journalCopy(value)))
}
// The runtime returns a thunk's result through its journal: a copy, never the object itself.
function journalCopy(value) {
  return value === undefined ? null : JSON.parse(JSON.stringify(value))
}
const phase = title => { phases.push(title) }
const log = text => { logs.push(text) }

const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor
const run = new AsyncFunction('args', 'agent', 'parallel', 'phase', 'log', body)
let result = null
let error = null
try {
  result = await run(scenario.args, agent, parallel, phase, log)
} catch (thrown) {
  error = (thrown && thrown.message) || String(thrown)
}
const unused = Object.fromEntries([...queues].filter(([, queue]) => queue.length))
process.stdout.write(`${JSON.stringify({ result, error, calls, logs, phases, unused })}\n`)
