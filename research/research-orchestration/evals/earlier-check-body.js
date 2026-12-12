// Live check of earlier-report reuse in researchRun. A pure-literal meta and the research block,
// copied between its markers from scripts/orchestration-block.js, go before this body; the result
// runs with one Workflow call. Two direct questions share one earlier report: the first offers it
// dated today, so the block marks it a candidate and the stage decides whether to reuse it; the
// second offers it with no date, so the block marks it start only and the stage must research
// afresh. The check passes when both reports are written, the second route reuses nothing, and a
// reused path, where one is returned, is the path offered to its question.

const CHECK = typeof args === 'string' ? JSON.parse(args) : args
const CHECK_EARLIER_QUESTION = 'How do public HTTP APIs tell clients their limits and when to retry?'
const CHECK_INPUT = {
  pluginRoot: CHECK.pluginRoot,
  reportsDir: CHECK.reportsDir,
  runsDir: CHECK.runsDir,
  topic: 'rate limit signalling in HTTP',
  topicSlug: 'rate-limit-signalling',
  language: 'English',
  depth: 'quick',
  appraise: false,
  labelPrefix: 'earlier',
  questions: [
    { id: 'headers', path: 'direct',
      question: 'Which response header fields does the IETF draft on RateLimit header fields for HTTP define, and what is the status of the draft?',
      earlier: [{ path: CHECK.earlierReport, question: CHECK_EARLIER_QUESTION, date: CHECK.today, source: 'cluster report of the focus test' }] },
    { id: 'status429', path: 'direct',
      question: 'Which RFC defines the HTTP status code 429 Too Many Requests, and does it require a Retry-After header?',
      earlier: [{ path: CHECK.earlierReport, question: CHECK_EARLIER_QUESTION, date: null, source: 'cluster report of the focus test' }] },
  ],
}

phase('Earlier reports')
const checkResult = await researchRun(CHECK_INPUT)
const checkRoute = id => (checkResult.routes || []).find(route => route.id === id) || null
const checkHeaders = checkRoute('headers')
const checkStatus = checkRoute('status429')
const checkFailures = []
if (!checkHeaders || !checkStatus) checkFailures.push('a question returned no route')
if (checkStatus && checkStatus.reused !== null) checkFailures.push('the start-only report was reused')
if (checkHeaders && checkHeaders.reused !== null && checkHeaders.reused !== CHECK.earlierReport) checkFailures.push('the reused path was not the one offered')
if ((checkResult.failures || []).length) checkFailures.push('the run reported failures')
return {
  passed: checkFailures.length === 0,
  checkFailures,
  routes: checkResult.routes,
  reports: checkResult.reports,
  failures: checkResult.failures,
}
