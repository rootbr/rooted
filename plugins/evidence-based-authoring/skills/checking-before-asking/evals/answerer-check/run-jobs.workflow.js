export const meta = {
  name: 'answerer-check-jobs',
  description: 'Answerer check: run one agent for each job file that make_jobs.py wrote and return each agent\'s JSON object',
  phases: [{ title: 'Run', detail: 'one agent for each job file; the model and the effort come from the cell' }],
}

// args: { jobsDir: absolute path, cells: [{ cell, count or jobs, model, effort, kind }] }
// kind is one of answerer, asker, sorter, judge and selects the schema of the agent's reply.
// The script reads no file: each agent reads its own job file. A cell never runs on the session's model
// by default: every cell names its model.

const text = { type: 'string' }
const list = { type: 'array', items: { type: 'string' } }
const SCHEMAS = {
  answerer: {
    type: 'object',
    properties: {
      answers: {
        type: 'array',
        items: {
          type: 'object',
          properties: {
            id: text, question: text, verdict: text, answer: text, quote: text, source: text,
            quotes: { type: 'array', items: { type: 'object', properties: { quote: text, source: text } } },
            searched: list, could_not_read: list,
          },
          required: ['id', 'verdict'],
        },
      },
    },
    required: ['answers'],
  },
  asker: {
    type: 'object',
    properties: {
      id: text, kind_first: text, kind_final: text, changes: text, outcome: text, answer: text, quote: text, source: text,
      searched: list, reason: text,
    },
    required: ['id', 'kind_final', 'outcome'],
  },
  sorter: {
    type: 'object',
    properties: {
      kinds: { type: 'array', items: { type: 'object', properties: { id: text, kind: text }, required: ['id', 'kind'] } },
    },
    required: ['kinds'],
  },
  judge: {
    type: 'object',
    properties: {
      labels: {
        type: 'array',
        items: { type: 'object', properties: { n: { type: 'integer' }, label: text, reason: text }, required: ['n', 'label'] },
      },
    },
    required: ['labels'],
  },
}

const config = typeof args === 'string' ? JSON.parse(args) : args
// A cell runs its jobs 1 to count, or the job numbers of `jobs` when a run is repeated after a failed check.
const jobs = config.cells.flatMap(c => (c.jobs || Array.from({ length: c.count }, (_, i) => i + 1)).map(n => ({ ...c, n })))
for (const job of jobs) {
  if (!SCHEMAS[job.kind]) throw new Error(`cell ${job.cell}: unknown kind ${job.kind}`)
  if (!job.model || /fable|mythos|inherit/i.test(job.model)) throw new Error(`cell ${job.cell}: name sonnet, opus or haiku as its model`)
}
log(`${jobs.length} jobs in ${config.cells.length} cells`)

phase('Run')
const results = await parallel(jobs.map(job => () => {
  const file = `${config.jobsDir}/${job.cell}/${String(job.n).padStart(2, '0')}.md`
  return agent(
    `Your whole task is the file ${file}. Read it and do exactly what it says. Return the JSON object it asks for and nothing else.`,
    { label: `${job.cell}:${job.n}`, phase: 'Run', model: job.model, effort: job.effort, agentType: 'agent-runs:brief-worker', schema: SCHEMAS[job.kind] },
  ).then(output => ({ cell: job.cell, n: job.n, output }), error => ({ cell: job.cell, n: job.n, output: null, error: String((error && error.message) || error) }))
}))

const done = results.filter(r => r && r.output)
log(`${done.length} of ${jobs.length} jobs returned an object`)
return { results: results.filter(Boolean), not_run: jobs.filter((_, i) => !results[i] || !results[i].output).map(j => `${j.cell}:${j.n}`) }
