// Runs scripts/orchestration-block.js, or the workflow script that carries it, outside the
// Workflow tool, for test_research_block.py.
//
// Usage: node research_block_harness.mjs <script.js> <scenario.json>
//
// A script that holds "export const meta" runs as a workflow whose args are { entry, ...input },
// the entry key left out when the scenario's entry is null; any other script is a bare block and
// runs with a call of the entry appended — "run", "map" or "appraise" for researchRun,
// researchMap or researchAppraise — or with no call when the entry is null.
//
//   scenario: { entry, input, files: { path: content }, stages: { label: [outcome, ...] },
//               today, args_as_json }
//   outcome:  { writes: { path: content } } | "unmarked" | null | { reject: message } | { results: [...] }
//   output:   { result, error, calls: [{ label, phase, prompt, options, schemaChars, operations, active }],
//               logs, phases, files, unused }
//
// `files` is the tree the run starts on, held in memory, and the output's `files` the tree it
// leaves. Each agent() call takes the next outcome queued under its label:
//   { writes }   the stage writes those files and returns
//   "unmarked"   the stage writes a file without the completion marker to each output its prompt names
//   null         the agent died: agent() returns null and no file changes
//   { reject }   agent() rejects with the message
//   { results }  the answer of a call that carries a schema, returned as it stands
// A call with no outcome queued does its work: a stage writes the bare completion marker to
// each path its prompt names in a line "Output path:", "Plan path:" or "Map copy path:" — a
// question-research stage the line "<!-- reused: none -->" before it, as a cluster report
// carries it — and a call with a schema — the run-files stage — carries out the operations of
// its prompt's "Operations:" line on the tree and returns one result per operation, with the
// scenario's today as its "today" when the scenario holds one. A finding block of a "blocks"
// operation runs from a "### " line to the next heading of the same or a higher level.
// args_as_json hands a workflow its args as one JSON string.
//
// Every agent() call settles after a macrotask, so the calls of one parallel() or pipeline()
// are in flight together: `active` lists the labels in flight when the call started.
// parallel() and pipeline() return JSON copies and leave null where a thunk or a stage
// rejected; a pipeline stage receives (previous result, item, index), the item first.
// `options` is the call's options without its schema, `schemaChars` the length of the schema
// as JSON, or null, `operations` the operations of a call with a schema, or null, and
// `unused` the outcomes no call consumed.
import { readFileSync } from 'node:fs'

const USAGE = 'usage: node research_block_harness.mjs <script.js> <scenario.json>'
const [scriptPath, scenarioPath] = process.argv.slice(2)
if (!scriptPath || !scenarioPath) stop(USAGE)
const source = readFileSync(scriptPath, 'utf8')
const scenario = JSON.parse(readFileSync(scenarioPath, 'utf8'))

const MARKER = '<!-- COMPLETE -->'
const META_EXPORT = /^export const meta\b/m
const OUTPUT_LINE = /^(?:Output path|Plan path|Map copy path): (.+)$/gm
const OPERATIONS_LINE = /^Operations: (.+)$/m
const QUESTION_RESEARCH = /^Prompt file: .*\/agents\/question-research\/prompt\.md$/m
const REUSED_NONE = '<!-- reused: none -->'
const BLOCK_OPENING = /^### /
const BLOCK_CLOSING = /^#{1,3} /

const files = new Map(Object.entries(scenario.files || {}))
const queues = new Map(Object.entries(scenario.stages || {}).map(([label, outcomes]) => [label, [...outcomes]]))
const calls = []
const logs = []
const phases = []
const inFlight = new Set()

// A fault of the scenario or of the harness's own reading ends the process, so that it cannot
// pass for a stage that failed and was dispatched again.
function stop(message) {
  console.error(message)
  process.exit(2)
}

function lastNonBlankLine(content) {
  const lines = content.split('\n').filter(line => line.trim() !== '')
  return lines.length ? lines[lines.length - 1] : ''
}

function findingBlocks(content, flag) {
  const blocks = []
  let current = null
  for (const line of content.split('\n')) {
    if (current && BLOCK_CLOSING.test(line)) {
      blocks.push(current)
      current = null
    }
    if (BLOCK_OPENING.test(line)) current = []
    if (current) current.push(line)
  }
  if (current) blocks.push(current)
  return blocks.filter(block => block.some(line => line.trim() === flag)).map(block => block.join('\n'))
}

function prefixedLines(content, prefixes) {
  return content.split('\n').filter(line => prefixes.some(prefix => line.startsWith(prefix)))
}

// One result per operation, as agents/run-files/prompt.md returns them; a copy answers under its "to".
function runOperation(operation) {
  const { op } = operation
  const content = files.get(operation.path) ?? ''
  switch (op) {
    case 'write':
      files.set(operation.path, operation.content)
      return { op, path: operation.path, ok: true }
    case 'empty':
      files.set(operation.path, '')
      return { op, path: operation.path, ok: true }
    case 'copy':
      if (!files.has(operation.from)) return { op, path: operation.to, ok: false, reason: `${operation.from} does not exist` }
      files.set(operation.to, files.get(operation.from))
      return { op, path: operation.to, ok: true }
    case 'read':
      return {
        op,
        path: operation.path,
        ok: true,
        exists: files.has(operation.path),
        lastLine: lastNonBlankLine(content),
        lines: prefixedLines(content, operation.prefixes),
      }
    case 'blocks':
      return { op, path: operation.path, ok: true, blocks: findingBlocks(content, operation.flag) }
    default:
      return stop(`${scenarioPath}: an operation the run-files stage does not know: ${JSON.stringify(operation)}`)
  }
}

function runFiles(operations) {
  const results = operations.map(runOperation)
  return 'today' in scenario ? { results, today: scenario.today } : { results }
}

function operationsOf(prompt, label) {
  const line = OPERATIONS_LINE.exec(prompt)
  if (!line) stop(`${label}: a call with a schema whose prompt has no "Operations:" line`)
  return JSON.parse(line[1])
}

function namedOutputs(prompt) {
  return [...prompt.matchAll(OUTPUT_LINE)].map(match => match[1])
}

function settle(label, prompt, operations) {
  const queue = queues.get(label)
  if (!queue || !queue.length) {
    if (operations) return runFiles(operations)
    const content = QUESTION_RESEARCH.test(prompt) ? `${REUSED_NONE}\n${MARKER}\n` : `${MARKER}\n`
    for (const path of namedOutputs(prompt)) files.set(path, content)
    return 'done'
  }
  const outcome = queue.shift()
  if (outcome === null) return null
  if (outcome === 'unmarked') {
    for (const path of namedOutputs(prompt)) files.set(path, 'a draft the stage left unfinished\n')
    return 'stopped early'
  }
  if (typeof outcome !== 'object') stop(`${scenarioPath}: an outcome of ${label} that is no outcome: ${JSON.stringify(outcome)}`)
  if ('reject' in outcome) throw new Error(outcome.reject)
  if ('results' in outcome) return outcome
  if ('writes' in outcome) {
    for (const [path, content] of Object.entries(outcome.writes)) files.set(path, content)
    return 'done'
  }
  return stop(`${scenarioPath}: an outcome of ${label} that is no outcome: ${JSON.stringify(outcome)}`)
}

async function agent(prompt, opts) {
  const { schema, ...options } = opts
  const operations = schema ? operationsOf(prompt, opts.label) : null
  calls.push({
    label: opts.label,
    phase: opts.phase ?? null,
    prompt,
    options,
    schemaChars: schema ? JSON.stringify(schema).length : null,
    operations,
    active: [...inFlight],
  })
  inFlight.add(opts.label)
  try {
    await new Promise(resolve => setTimeout(resolve, 0))
    return settle(opts.label, prompt, operations)
  } finally {
    inFlight.delete(opts.label)
  }
}

// The runtime returns a result through its journal: a copy, never the object itself.
function journalCopy(value) {
  return value === undefined ? null : JSON.parse(JSON.stringify(value))
}

async function settledCopies(started) {
  const settled = await Promise.allSettled(started)
  return settled.map(outcome => (outcome.status === 'fulfilled' ? journalCopy(outcome.value) : null))
}

function parallel(thunks) {
  return settledCopies(thunks.map(thunk => thunk()))
}

async function throughStages(item, index, stages) {
  let previous = journalCopy(item)
  for (const stage of stages) previous = await stage(previous, journalCopy(item), index)
  return previous
}

function pipeline(items, ...stages) {
  return settledCopies(items.map((item, index) => throughStages(item, index, stages)))
}

const phase = title => { phases.push(title) }
const log = text => { logs.push(text) }

const HOOKS = ['agent', 'parallel', 'pipeline', 'phase', 'log']
const hooks = [agent, parallel, pipeline, phase, log]
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor

// The Workflow tool runs a script as a module body with top-level await and return; an async
// function body accepts both once the one export statement is a plain declaration.
function workflowRun() {
  const input = scenario.input || {}
  const args = scenario.entry == null ? { ...input } : { entry: scenario.entry, ...input }
  const body = source.replace(META_EXPORT, 'const meta')
  return new AsyncFunction('args', ...HOOKS, body)(scenario.args_as_json ? JSON.stringify(args) : args, ...hooks)
}

function blockRun() {
  const { entry } = scenario
  const call = entry == null ? '' : `\nreturn await research${entry[0].toUpperCase()}${entry.slice(1)}(input)`
  return new AsyncFunction('input', ...HOOKS, source + call)(scenario.input, ...hooks)
}

let result = null
let error = null
try {
  result = await (META_EXPORT.test(source) ? workflowRun() : blockRun())
} catch (thrown) {
  error = (thrown && thrown.message) || String(thrown)
}
const unused = Object.fromEntries([...queues].filter(([, queue]) => queue.length))
const output = { result: result === undefined ? null : result, error, calls, logs, phases, files: Object.fromEntries(files), unused }
process.stdout.write(`${JSON.stringify(output)}\n`)
