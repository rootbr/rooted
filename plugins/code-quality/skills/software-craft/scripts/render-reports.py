#!/usr/bin/env python3
"""Render the two craft review reports from the workflow's verified findings.

Inputs:
  --verdicts craft/verdicts.json    the workflow's `findings` array after Verify: each
                                    finding carries `verdict` and, for a rejected Critical
                                    or Major, a `ruling`, or a `not_run` mark
  --findings craft/findings.json    the find stage's checkpoint, whose `not_run` entries of
                                    stage "find" name the finder jobs that did not run and
                                    whose `raw` entries with an empty findings array name the
                                    jobs that ran clean; a file that cannot be read stops the
                                    render, since a report without them could read as complete
  --plan     craft/plan.json        the inventory (diff, files with their added lines,
                                    languages, size, skipped files), the jobs the cap dropped
                                    and the card index; a card's path names its cards
                                    directory, whose provenance map (cardlib.provenance_map_path)
                                    holds the line that supplies the finding's one-line source
                                    (cardlib.source_pointer)
  --out      <path>                 the review report; the rejection report lands next to
                                    it with a `-rejections` suffix
  --title    <text>                 the report title (task, ticket id or branch)
  --passes   <text>                 one line naming the passes that ran (optional)
  --built    <file>                 optional: the developer agent's report, quoted in a
                                    "What was built" section
  --fix-round <text>                optional: one line on the fix round (findings fixed, left)
Writes exactly the two Markdown files; standard library only.

A finding reaches the review report when its verdict is confirmed, upgraded or
modified, or when a ruling restored it (`refuted`) or left it uncertain (flagged
for the author). A rejected or downgraded finding goes to the rejection report;
a downgraded finding also stays in the review report at its new severity. A finding
with a `not_run` mark, or without a verdict, is unsettled: its skeptic, second
skeptic or arbiter returned nothing, so it sits in neither list and both reports name
it under its own heading, beside the finder jobs that were not reviewed. Critical and
major findings are shown in full, minor findings and suggestions in a table followed by
each one's code and fix as fenced blocks. A location reads `path:line` where the
finding's code stands on an added line of the plan's inventory, the line of its first
line, else `path`. The executive summary prints every line on every review, a count of
zero included, so each line keeps its place: the files skipped and the jobs the cap
dropped stand on the Not searched line. The recommendation of a complete review
follows the gravest severity shown and names that severity's count: Block for a
critical finding, Fix before merge for a major one, Merge with fixes for a minor one,
else Merge. An incomplete review, one with a finder job not reviewed or a finding
unsettled, says so and names the bundle-run calls that run that part again; it keeps
Block or Fix before merge beside that note and otherwise names no merge verdict. Bold
marks the recommendation's verdict alone.
"""
import collections
import functools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cardlib import SEVERITIES, provenance_map_path, read_provenance, source_pointer  # noqa: E402

SEV_ORDER = {severity: rank for rank, severity in enumerate(SEVERITIES)}
GRAVE = ("critical", "major")   # shown in full; the rest sit in the table
# The recommendation the gravest severity among the shown findings sets in a complete review; none of these shown → Merge.
RECOMMENDATIONS = (("critical", "Block"), ("major", "Fix before merge"), ("minor", "Merge with fixes"))


@functools.lru_cache(maxsize=None)
def provenance_lines(map_path):
    return read_provenance(map_path)


def source_line(card_path, rule_id):
    """The one-line source pointer of a card: the first citation of its provenance line, looked up by
    rule_id in the map beside the card's directory; empty when the map holds no line for it."""
    line = provenance_lines(provenance_map_path(os.path.dirname(os.path.abspath(card_path)))).get(rule_id, "")
    return source_pointer(line)


def final_severity(f):
    r = f.get("ruling") or {}
    v = f.get("verdict") or {}
    return (r.get("final_severity") or v.get("final_severity") or f.get("severity") or "minor").lower()


# The side that returned nothing, by the stage of a finding's not-run mark.
UNANSWERED = {"verify": "the skeptic (verify)", "defend": "the second skeptic (defend)", "arbiter": "the arbiter (arbiter)"}


def disposition(f):
    """One of: report, flagged, rejected, downgraded, unsettled."""
    if f.get("not_run") or not f.get("verdict"):
        return "unsettled"
    r = f.get("ruling") or {}
    v = f.get("verdict") or {}
    verdict = (v.get("verdict") or "confirmed").lower()
    if r:
        ruling = (r.get("ruling") or "").lower()
        if ruling == "refuted":
            return "report"
        if ruling == "uncertain":
            return "flagged"
        return "rejected"
    if verdict == "rejected":
        return "rejected"
    if verdict == "downgraded":
        return "downgraded"
    return "report"


def body_of(f):
    c = (f.get("verdict") or {}).get("corrected_finding") or {}
    return {k: c.get(k) or f.get(k, "") for k in ("file", "symbol", "code", "problem", "fix", "rationale")}


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def lang_of(plan, path):
    for f in plan.get("inventory", {}).get("files", []):
        if f.get("path") == path:
            return f.get("language") or ""
    return ""


def hunks_of(plan, path):
    """The added lines the plan's inventory holds for a file, the config record of the META cards
    included: one list of (line number, text) per hunk."""
    inv = plan.get("inventory", {})
    for record in list(inv.get("files", [])) + ([inv["config_file"]] if inv.get("config_file") else []):
        if record.get("path") == path:
            return [[(line["no"], line["text"]) for line in hunk.get("lines", [])] for hunk in record.get("hunks", [])]
    return []


def head_line(plan, path, code):
    """The line number of the added line that holds the first line of the finding's code, or None
    when no added line holds it; among several, the one whose following lines hold the most of
    the code's following lines, the first on a tie."""
    wanted = [line.strip() for line in str(code or "").split("\n") if line.strip()]
    best = None
    for hunk in hunks_of(plan, path) if wanted else ():
        for index, (number, text) in enumerate(hunk):
            if wanted[0] not in text:
                continue
            following = sum(1 for k, line in enumerate(wanted[1:], 1) if index + k < len(hunk) and line in hunk[index + k][1])
            if best is None or following > best[0]:
                best = (following, number)
    return best[1] if best else None


def location(plan, body):
    line = head_line(plan, body["file"], body["code"])
    where = f"{body['file']}:{line}" if line else body["file"]
    return f"`{esc(where)}` · `{esc(body['symbol'])}`"


# The deny-list reasons of files that are not part of the change under review: the review's own
# output, and config.md, which the META cards audit through its own record.
NOT_PART_OF_THE_CHANGE = ("review output", "review config")


def not_searched(plan):
    """The files the pre-pass skipped from the change, counted by reason, and the jobs the cap dropped."""
    skipped = [s for s in plan.get("inventory", {}).get("skipped", []) if s.get("reason") not in NOT_PART_OF_THE_CHANGE]
    return skipped, list(plan.get("dropped_jobs", []))


# The header strings of a report: its title, the passes line, the developer's report, the fix-round line.
ReportText = collections.namedtuple("ReportText", "title passes built fix_round")
# What both reports are built from: the findings, grouped by disposition, with the shown ones sorted;
# not_reviewed holds the `not_run` entries of stage "find", the finder jobs that did not run, and
# clean the raw entries of the finder jobs that returned an empty findings array.
Review = collections.namedtuple("Review", "findings groups shown plan cards not_reviewed clean")
DISPOSITIONS = ("report", "flagged", "rejected", "downgraded", "unsettled")


def review_of(findings, plan, not_reviewed, clean=()):
    groups = {name: [] for name in DISPOSITIONS}
    for f in findings:
        groups[disposition(f)].append(f)
    shown = groups["report"] + groups["downgraded"]
    shown.sort(key=lambda f: (SEV_ORDER.get(final_severity(f), 9), body_of(f)["file"]))
    cards = {c["rule_id"]: c for c in plan.get("cards", [])}
    return Review(findings, groups, shown, plan, cards, list(not_reviewed), list(clean))


def unanswered(f):
    return UNANSWERED[(f.get("not_run") or {}).get("stage") or "verify"]


def job_line(entry, review):
    """One finder job that did not run: its label, its rule and what the rule is."""
    source = entry.get("source") or ""
    if source == "LOGIC":
        what = "logic and correctness pass"
    else:
        what = title_of({"rule_id": source, "problem": ""}, review.cards, review.plan) or "project invariant"
    return f"- `{entry.get('label', '?')}` — `{source}` · {what}"


def incomplete(review):
    return bool(review.not_reviewed or review.groups["unsettled"])


def only_flags(keys):
    return " ".join(f"--only '{key}'" for key in keys)


def incomplete_note(review):
    """What an incomplete review misses and the bundle-run calls that run that part again."""
    unsettled = review.groups["unsettled"]
    runs = []
    if review.not_reviewed:
        runs.append("run the jobs again with `scripts/bundle-run.py <the run's options> --stage find "
                    f"{only_flags(entry.get('label', '?') for entry in review.not_reviewed)}` and verify what they find")
    if unsettled:
        runs.append("settle the findings with `scripts/bundle-run.py <the run's options> --stage verify --findings craft/findings.json "
                    f"{only_flags(f.get('id', f['rule_id']) for f in unsettled)}`")
    return f"review incomplete: {len(review.not_reviewed)} finder job(s) not reviewed, {len(unsettled)} finding(s) unsettled; {'; '.join(runs)}"


def basis(counts):
    """The count the merge verdict rests on: the findings at the gravest severity shown."""
    gravest = next((severity for severity, _advice in RECOMMENDATIONS if counts[severity]), None)
    return f"{counts[gravest]} {gravest} finding(s)" if gravest else "no critical, major or minor finding"


def recommendation_line(review, counts):
    """A merge verdict with its basis for a complete review; an incomplete one keeps only the verdict
    a critical or major finding sets, beside the note of what to run."""
    if not incomplete(review):
        return f"- Recommendation: **{recommendation(counts)}** — {basis(counts)}"
    if any(counts[severity] for severity in GRAVE):
        return f"- Recommendation: **{recommendation(counts)}** — {basis(counts)}; {incomplete_note(review)}"
    return f"- Recommendation: **No merge verdict** — {incomplete_note(review)}"


def not_searched_line(plan):
    skipped, dropped = not_searched(plan)
    reasons = collections.Counter(s.get("reason", "?") for s in skipped)
    by_reason = f" ({', '.join(f'{n} {reason}' for reason, n in sorted(reasons.items()))})" if reasons else ""
    return f"- Not searched: {len(skipped)} file(s) skipped{by_reason}; {len(dropped)} finder job(s) dropped by the job cap"


def executive_summary(review, text):
    g = review.groups
    inv = review.plan.get("inventory", {})
    counts = {s: sum(1 for f in review.shown if final_severity(f) == s) for s in SEV_ORDER}
    languages = ", ".join(f"{k} {v}" for k, v in sorted((inv.get("languages") or {}).items())) or "n/a"
    return ["## Executive Summary",
            f"- Reviewed: `{inv.get('diff_ref', '?')}` ({inv.get('mode', '?')}) — {inv.get('file_count', 0)} files ({inv.get('size_class') or 'n/a'}); languages: {languages}",
            f"- Passes: {text.passes or default_passes(review.plan)}",
            not_searched_line(review.plan),
            f"- Findings: {len(review.shown)} ({', '.join(f'{counts[s]} {s}' for s in SEVERITIES)})",
            f"- Verification: {len(review.findings)} raw findings → {len(g['report'])} confirmed, {len(g['downgraded'])} downgraded, {len(g['rejected'])} rejected, {len(g['flagged'])} flagged for the author, {len(g['unsettled'])} unsettled",
            f"- Not reviewed: {len(review.not_reviewed)} finder job(s); {len(g['unsettled'])} finding(s) unsettled",
            f"- Fix round: {text.fix_round or 'none'}",
            recommendation_line(review, counts)]


def grave_lines(review):
    grave = [f for f in review.shown if final_severity(f) in GRAVE]
    out = ["## Critical & Major Findings", ""]
    if not grave:
        out += ["None.", ""]
    for f in grave:
        b = body_of(f)
        lang = lang_of(review.plan, b["file"])
        out += [f"### {f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)}",
                f"- Severity: {final_severity(f).capitalize()}" + (f" _(downgraded from {f.get('severity')})_" if f in review.groups["downgraded"] else ""),
                f"- Rule: {rule_line(f, review.cards)}",
                f"- Location: {location(review.plan, b)}",
                "- Code:", f"  ```{lang}", indent(b["code"]), "  ```",
                f"- Problem: {b['problem']}",
                "- Suggested fix:", f"  ```{lang}", indent(b["fix"]), "  ```",
                f"- Rationale: {b['rationale']}"]
        note = (f.get("verdict") or {}).get("note")
        if note and (f.get("verdict") or {}).get("verdict") in ("modified", "upgraded", "downgraded"):
            out.append(f"- Verifier note: {note}")
        if f.get("also"):
            out.append(f"- Also flagged by: {', '.join(f['also'])}")
        out.append("")
    return out


def light_lines(review):
    """The minor findings and suggestions: a table as the overview, then each one's code and fix
    as fenced blocks under its id, so no code loses its line breaks to a table cell."""
    light = [f for f in review.shown if final_severity(f) in ("minor", "suggestion")]
    out = ["## Minor & Suggestions", "", "| # | Severity | Rule | Location | Finding |", "|---|---|---|---|---|"]
    for f in light:
        b = body_of(f)
        out.append(f"| {f.get('id', f['rule_id'])} | {final_severity(f).capitalize()} | `{f['rule_id']}` | {location(review.plan, b)} | {esc(b['problem'])} |")
    if not light:
        out.append("| — | — | — | — | none |")
    out.append("")
    for f in light:
        b = body_of(f)
        lang = lang_of(review.plan, b["file"])
        out += [f"### {f.get('id', f['rule_id'])}",
                "- Code:", f"  ```{lang}", indent(b["code"]), "  ```",
                "- Suggested fix:", f"  ```{lang}", indent(b["fix"]), "  ```", ""]
    return out


def flagged_lines(review):
    flagged = review.groups["flagged"]
    if not flagged:
        return []
    out = ["## Needs the author's decision", "",
           "A skeptic rejected each of these, a second skeptic defended it, and the arbiter could not settle it from the evidence.", ""]
    for f in flagged:
        b = body_of(f)
        r = f.get("ruling") or {}
        out += [f"### {f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)}",
                f"- Severity: {final_severity(f).capitalize()}",
                f"- Location: {location(review.plan, b)}",
                f"- Problem: {b['problem']}",
                f"- Rejection: {(f.get('verdict') or {}).get('evidence', '')}",
                f"- Defense: {(f.get('defense') or {}).get('evidence', '')}",
                f"- Arbiter: {r.get('note', '')}", ""]
    return out


def rejection_evidence(f):
    """The first skeptic's rejection of an unsettled finding, where it gave one."""
    v = f.get("verdict") or {}
    return [f"- Rejection: {v.get('evidence', '')}"] if v.get("verdict") == "rejected" else []


def unsettled_section(review):
    """The review report's account of each unsettled finding, in full."""
    if not review.groups["unsettled"]:
        return []
    out = ["## Unsettled findings", "",
           "No agent judged these to the end: the side named for each returned nothing after a retry, so each is neither confirmed nor rejected.", ""]
    for f in review.groups["unsettled"]:
        b = body_of(f)
        out += [f"### {f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)}",
                f"- Severity as found: {str(f.get('severity', '')).capitalize()}",
                f"- Rule: {rule_line(f, review.cards)}",
                f"- Location: {location(review.plan, b)}",
                f"- Problem: {b['problem']}",
                f"- Not answered: {unanswered(f)}"] + rejection_evidence(f)
        if f.get("defense"):
            out.append(f"- Defense: {f['defense'].get('evidence', '')}")
        out.append("")
    return out


def unsettled_rejections(review):
    """The rejection report's short account of each unsettled finding."""
    if not review.groups["unsettled"]:
        return []
    out = ["## Unsettled Findings", "",
           "Neither rejected nor confirmed: the side named for each returned nothing after a retry; the review report shows each in full.", ""]
    for f in review.groups["unsettled"]:
        b = body_of(f)
        out += [f"### {f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)}",
                f"- Rule: `{f['rule_id']}`",
                f"- Location: {location(review.plan, b)}",
                f"- Not answered: {unanswered(f)}"] + rejection_evidence(f) + [""]
    return out


def not_reviewed_section(heading, intro, review):
    if not review.not_reviewed:
        return []
    return [heading, "", intro, ""] + [job_line(entry, review) for entry in review.not_reviewed] + [""]


def not_searched_section(review):
    """The rejection report's list of what the review did not search: each skipped file with its
    reason, and each job the cap dropped."""
    skipped, dropped = not_searched(review.plan)
    if not skipped and not dropped:
        return []
    out = ["## Not Searched", "", "No finder read these files or ran these jobs, so nothing in them was submitted to verification.", ""]
    out += [f"- `{s.get('path', '?')}` — skipped: {s.get('reason', '?')}" for s in skipped]
    out += [f"- `{d.get('id', '?')}` — dropped by the job cap ({d.get('severity', '?')}, {d.get('added_lines', '?')} lines)" for d in dropped]
    return out + [""]


def ran_clean_section(review):
    if not review.clean:
        return []
    return (["## Ran Clean", "", "These finder jobs ran and returned no finding.", ""]
            + [job_line(entry, review) for entry in review.clean] + [""])


def rejection_report(review, title):
    g = review.groups
    out = [f"# {title} — Rejection Report", "", "## Summary",
           f"- Raw findings submitted to verification: {len(review.findings)}",
           f"- Confirmed (in review report): {len(g['report'])}",
           f"- Rejected: {len(g['rejected'])}", f"- Downgraded: {len(g['downgraded'])}",
           f"- Modified: {sum(1 for f in review.findings if (f.get('verdict') or {}).get('verdict') == 'modified')}",
           f"- Flagged for the author: {len(g['flagged'])}",
           f"- Unsettled (not judged): {len(g['unsettled'])}",
           f"- Finder jobs not reviewed: {len(review.not_reviewed)}",
           f"- Finder jobs that ran clean: {len(review.clean)}", "", "## Rejected Findings", ""]
    if not g["rejected"]:
        out += ["None.", ""]
    for f in g["rejected"]:
        b = body_of(f)
        r = f.get("ruling") or {}
        out += [f"### ~~{f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)}~~",
                f"- Original severity: {f.get('severity', '').capitalize()}",
                f"- Rule: `{f['rule_id']}`",
                f"- Location: {location(review.plan, b)}",
                f"- Original finding: {b['problem']}",
                "- Verdict: Rejected" + (" (upheld by the arbiter)" if r else ""),
                f"- Evidence: {(f.get('verdict') or {}).get('evidence', '')}"]
        if r:
            out.append(f"- Arbiter: {r.get('evidence', '')} {r.get('note', '')}".rstrip())
        out.append("")
    out += ["## Downgraded Findings", ""]
    if not g["downgraded"]:
        out += ["None.", ""]
    for f in g["downgraded"]:
        v = f.get("verdict") or {}
        out += [f"### {f.get('id', f['rule_id'])}: {title_of(f, review.cards, review.plan)} _({f.get('severity')} → {final_severity(f)})_",
                f"- Original severity: {f.get('severity', '').capitalize()}",
                f"- Rule: `{f['rule_id']}`",
                "- Verdict: Downgraded",
                f"- Evidence: {v.get('evidence', '')}", ""]
    return out + unsettled_rejections(review) + not_reviewed_section(
        "## Not Reviewed", "Finder jobs that returned nothing after a retry; nothing they would have found was submitted to verification.", review
    ) + not_searched_section(review) + ran_clean_section(review)


def render(findings, plan, text, not_reviewed=(), clean=()):
    """The review report, the rejection report and the executive summary's lines."""
    review = review_of(findings, plan, not_reviewed, clean)
    summary = executive_summary(review, text)
    out = [f"# {text.title} Craft Review", ""] + summary + [""]
    if text.built:
        out += ["## What was built", "", text.built.strip(), ""]
    out += grave_lines(review) + light_lines(review) + flagged_lines(review) + unsettled_section(review)
    out += not_reviewed_section(
        "## Not reviewed", "These finder jobs returned nothing after a retry, so their rule did not review the slice named after the colon.", review)
    return "\n".join(out), "\n".join(rejection_report(review, text.title)), summary


def recommendation(counts):
    """The merge recommendation of RECOMMENDATIONS that the gravest severity shown sets."""
    return next((advice for severity, advice in RECOMMENDATIONS if counts[severity]), "Merge")


def default_passes(plan):
    return f"{len(plan.get('jobs', []))} card jobs and {len(plan.get('slices', []))} logic slices"


def title_of(f, cards, plan=None):
    c = cards.get(f["rule_id"])
    if c:
        return c["title"]
    for pc in ((plan or {}).get("project_cards") or {}).get("cards", []):
        if pc.get("rule_id") == f["rule_id"]:
            return pc.get("title", f["rule_id"])
    words = str(f.get("problem", "")).split()
    out = ""
    for w in words:
        if len(out) + len(w) + 1 > 72:
            return out + " …"
        out = (out + " " + w).strip()
    return out


def rule_line(f, cards):
    if f["rule_id"] in cards:
        pointer = source_line(cards[f["rule_id"]]["path"], f["rule_id"])
        return f"`{f['rule_id']}` — {pointer}" if pointer else f"`{f['rule_id']}`"
    if f["rule_id"] == "LOGIC":
        return "`LOGIC` — logic and correctness pass (no card)"
    return f"`{f['rule_id']}` — project invariant from config.md"


def indent(code):
    return "\n".join("  " + l for l in str(code or "").split("\n"))


def read_checkpoint(path):
    try:
        with open(path, encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, ValueError) as error:
        sys.exit(f"render-reports: --findings {path}: {error}")
    return data.get("result", data) if isinstance(data, dict) else data


def find_gaps(checkpoint):
    """The `not_run` entries of stage "find" in the find stage's checkpoint; a bare findings array names none."""
    if not isinstance(checkpoint, dict):
        return []
    return [entry for entry in checkpoint.get("not_run") or [] if isinstance(entry, dict) and entry.get("stage") == "find"]


def clean_jobs(checkpoint):
    """The `raw` entries of the find stage's checkpoint whose findings array is empty: the jobs that
    ran and found nothing; an entry whose findings are null did not run and is not clean."""
    if not isinstance(checkpoint, dict):
        return []
    return [entry for entry in checkpoint.get("raw") or [] if isinstance(entry, dict) and entry.get("findings") == []]


def main(argv):
    opts = {"verdicts": "craft/verdicts.json", "findings": "craft/findings.json", "plan": "craft/plan.json", "out": None,
            "title": "Review", "passes": "", "built": None, "fix_round": ""}
    i = 0
    while i < len(argv):
        k = argv[i][2:].replace("-", "_")
        if k not in opts:
            sys.exit(f"render-reports: unknown option {argv[i]}")
        opts[k] = argv[i + 1]
        i += 2
    if not opts["out"]:
        sys.exit("render-reports: --out is required")
    with open(opts["verdicts"], encoding="utf-8") as handle:
        data = json.load(handle)
    findings = data["findings"] if isinstance(data, dict) else data
    with open(opts["plan"], encoding="utf-8") as handle:
        plan = json.load(handle)
    checkpoint = read_checkpoint(opts["findings"])
    not_reviewed, clean = find_gaps(checkpoint), clean_jobs(checkpoint)
    built = ""
    if opts["built"]:
        with open(opts["built"], encoding="utf-8") as handle:
            built = handle.read()
    text = ReportText(opts["title"], opts["passes"], built, opts["fix_round"])
    report, rejections, summary = render(findings, plan, text, not_reviewed, clean)
    root, ext = os.path.splitext(opts["out"])
    rej_path = f"{root}-rejections{ext or '.md'}"
    os.makedirs(os.path.dirname(os.path.abspath(opts["out"])), exist_ok=True)
    with open(opts["out"], "w", encoding="utf-8") as handle:
        handle.write(report + "\n")
    with open(rej_path, "w", encoding="utf-8") as handle:
        handle.write(rejections + "\n")
    print("\n".join(summary))
    print(f"\nReview report: {opts['out']}\nRejection report: {rej_path}")


if __name__ == "__main__":
    main(sys.argv[1:])
