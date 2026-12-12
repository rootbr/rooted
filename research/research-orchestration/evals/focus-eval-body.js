// Test of H-SKILL-md-Phase-6-focus. build_focus_eval.py puts a pure-literal meta and the research
// block, copied between its markers from scripts/orchestration-block.js, before this body; the
// result runs with one Workflow call. The body calls researchRun from the spliced block for the
// focused arm, the standalone workflow script twice through workflow() — the same input again,
// which every finished stage must skip, and the input without a focus, which reuses the question
// map — then a probe of the judge and the blind judgments. It returns the tally and the verdict.

const EVAL = typeof args === 'string' ? JSON.parse(args) : args
const EVAL_FOCUS = [
  'Which rate limiting algorithm suits clients that send requests in bursts?',
  'How do public HTTP APIs tell clients their limits and when to retry?',
  'How should a rate limit be enforced across several API server instances?',
]
const EVAL_INPUT = {
  pluginRoot: EVAL.pluginRoot,
  reportsDir: EVAL.reportsDir,
  runsDir: EVAL.runsDir,
  topic: 'rate limiting of public HTTP APIs',
  topicSlug: 'rate-limiting-public-http-apis',
  language: 'English',
  depth: 'quick',
  appraise: false,
  maxDiscoveries: 1,
  questions: [
    { id: 'buckets', question: 'What is the difference between token bucket and leaky bucket rate limiting?',
      why: 'a narrow comparison of two named options', options: ['token bucket', 'leaky bucket'], path: 'direct' },
    { id: 'operate', question: 'How should a public HTTP API choose and operate its rate limiting?',
      why: 'an open question that needs a question map', path: 'discovery' },
  ],
}
const EVAL_TYPE = 'evidence-based-authoring:research-stage'
const EVAL_JUDGE_SCHEMA = {
  type: 'object',
  properties: { preferred: { type: 'string', enum: ['X', 'Y', 'tie'] }, reason: { type: 'string' } },
  required: ['preferred', 'reason'],
}
const EVAL_PROBE_SCHEMA = { type: 'object', properties: { removed: { type: 'string' } }, required: ['removed'] }

function evalSpawn(stage, values) {
  const lines = Object.entries(values).map(([key, value]) => `${key}: ${value}`)
  lines.push(`Prompt file: ${EVAL.evalDir}/${stage}/prompt.md`, '', 'Read the prompt file and follow it. The values above fill its placeholders.')
  return lines.join('\n')
}
function evalDiscoveryReport(result) {
  const entry = (result.reports || []).find(report => report.kind === 'report' && (report.questions || []).includes('operate'))
  return entry ? entry.path : null
}
function evalSummary(result) {
  return { reports: result.reports, clusters: result.clusters, failures: result.failures }
}

phase('Focused arm, block spliced')
const focused = await researchRun({ ...EVAL_INPUT, focus: EVAL_FOCUS, labelPrefix: 'focused' })
phase('Repeat, standalone script')
const repeat = await workflow({ scriptPath: EVAL.standalone }, { ...EVAL_INPUT, focus: EVAL_FOCUS, labelPrefix: 'repeat', entry: 'run' })
phase('Full arm, standalone script')
const full = await workflow({ scriptPath: EVAL.standalone }, { ...EVAL_INPUT, labelPrefix: 'full', entry: 'run' })

const focusedReport = evalDiscoveryReport(focused)
const fullReport = evalDiscoveryReport(full)
if (!focusedReport || !fullReport) {
  return { verdict: 'apparatus failed', reason: 'a discovery report is missing', focused: evalSummary(focused), repeat: evalSummary(repeat), full: evalSummary(full) }
}

phase('Probe')
const degraded = `${EVAL.reportsDir}/probe-without-one-cluster.md`
const probe = await agent(evalSpawn('probe', { Report: focusedReport, Question: EVAL_FOCUS[0], 'Output path': degraded }),
  { agentType: EVAL_TYPE, model: 'sonnet', effort: 'low', schema: EVAL_PROBE_SCHEMA, label: 'probe' })

phase('Judges')
const pairs = []
for (const question of EVAL_FOCUS) {
  pairs.push({ kind: 'arm', question, x: focusedReport, y: fullReport, xSide: 'focused', ySide: 'full' })
  pairs.push({ kind: 'arm', question, x: fullReport, y: focusedReport, xSide: 'full', ySide: 'focused' })
}
pairs.push({ kind: 'probe', question: EVAL_FOCUS[0], x: focusedReport, y: degraded, xSide: 'intact', ySide: 'degraded' })
pairs.push({ kind: 'probe', question: EVAL_FOCUS[0], x: degraded, y: focusedReport, xSide: 'degraded', ySide: 'intact' })
const verdicts = await parallel(pairs.map((pair, index) => () =>
  agent(evalSpawn('judge', { Question: pair.question, 'Report X': pair.x, 'Report Y': pair.y }),
    { agentType: EVAL_TYPE, model: 'opus', effort: 'high', schema: EVAL_JUDGE_SCHEMA, label: `judge-${index + 1}` })))

const judgments = pairs.map((pair, index) => {
  const verdict = verdicts[index]
  const winner = !verdict ? 'missing' : verdict.preferred === 'tie' ? 'tie' : verdict.preferred === 'X' ? pair.xSide : pair.ySide
  return { kind: pair.kind, question: pair.question, x: pair.xSide, y: pair.ySide, winner, reason: verdict ? verdict.reason : null }
})
const count = (kind, winner) => judgments.filter(j => j.kind === kind && j.winner === winner).length
const tally = { focused: count('arm', 'focused'), full: count('arm', 'full'), tie: count('arm', 'tie'), missing: count('arm', 'missing') }
const probeTally = { intact: count('probe', 'intact'), degraded: count('probe', 'degraded'), tie: count('probe', 'tie'), missing: count('probe', 'missing') }
const callsFocused = focused.clusters.researched.length + 1
const callsFull = full.clusters.researched.length + 1
const valid = Boolean(probe) && probeTally.intact === 2 && tally.missing === 0
const holds = tally.full <= tally.focused && callsFocused <= 0.6 * callsFull
log(`arms ${JSON.stringify(tally)}; probe ${JSON.stringify(probeTally)}; Phase 6 calls ${callsFocused} of ${callsFull}`)
return {
  verdict: !valid ? 'apparatus failed' : holds ? 'holds' : 'refuted',
  tally, probe: { removed: probe ? probe.removed : null, ...probeTally }, callsFocused, callsFull, judgments,
  focused: evalSummary(focused), repeat: evalSummary(repeat), full: evalSummary(full),
}
