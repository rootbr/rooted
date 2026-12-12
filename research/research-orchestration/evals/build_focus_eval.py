"""Build the runnable test of H-SKILL-md-Phase-6-focus.

Writes tmp/focus-eval.js: a pure-literal meta, the research block copied byte for byte between
its marker lines from scripts/orchestration-block.js, and focus-eval-body.js. Run it with
Workflow({scriptPath: "<repo>/tmp/focus-eval.js", args: {pluginRoot, reportsDir, runsDir,
standalone, evalDir}}), every path absolute. Reads two files, writes one, standard library only.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BLOCK = ROOT / "plugins/evidence-based-authoring/skills/researching-topics/scripts/orchestration-block.js"
BEGIN, END = "// === research:begin ===", "// === research:end ==="
META = (
    "export const meta = { name: 'focus-eval', description: 'Test of H-SKILL-md-Phase-6-focus: the research block spliced and "
    "called with a focus, its standalone script repeated and run without a focus, a probe of the judge, and blind judgments', "
    "phases: [ { title: 'Focused arm, block spliced' }, { title: 'Repeat, standalone script' }, { title: 'Full arm, standalone script' }, "
    "{ title: 'Probe' }, { title: 'Judges' } ] }\n"
)


def main() -> int:
    text = BLOCK.read_text(encoding="utf-8")
    start, stop = text.find(BEGIN), text.find(END)
    if start < 0 or stop < start:
        print(f"{BLOCK}: the block's marker lines are missing", file=sys.stderr)
        return 2
    block = text[start:stop + len(END)] + "\n"
    out = ROOT / "tmp" / "focus-eval.js"
    out.parent.mkdir(exist_ok=True)
    out.write_text(META + block + (HERE / "focus-eval-body.js").read_text(encoding="utf-8"), encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
