#!/usr/bin/env python3
"""Unit tests for static-craft.py: hunk parsing in each fixture language, language
detection and the deny-list, trigger and signal selection, every structural signal per
language, the dispatch of a language card, slice merge and split, the job cap per corpus
and for the META cards apart, and its log, the language-neutral and the Java candidates, the working-tree mode, the
META cards on config.md, and the empty-diff case, plus end-to-end runs on a temporary
git repository.

Run:  python3 -m unittest discover -s maintenance/tests -p 'test_*.py'   (from the skill directory)
"""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(os.path.dirname(HERE))
SCRIPTS = os.path.join(SKILL, "scripts")
sys.path.insert(0, SCRIPTS)
spec = importlib.util.spec_from_file_location("static_craft", os.path.join(SCRIPTS, "static-craft.py"))
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)

DIFF = """diff --git a/src/app/cache.py b/src/app/cache.py
index 1111111..2222222 100644
--- a/src/app/cache.py
+++ b/src/app/cache.py
@@ -10,0 +11,2 @@ class Cache:
+    if key not in self.store: self.store[key] = load(key)
+    self.counter += 1
@@ -30 +32 @@ class Cache:
-    old line
+    new line
diff --git a/src/web/api.ts b/src/web/api.ts
new file mode 100644
index 0000000..3333333
--- /dev/null
+++ b/src/web/api.ts
@@ -0,0 +1,3 @@
+export function api(): void {
+  render(order, true);
+}
diff --git a/src/app/gone.go b/src/app/gone.go
deleted file mode 100644
index 4444444..0000000
--- a/src/app/gone.go
+++ /dev/null
@@ -1,2 +0,0 @@
-package app
-func gone() {}
diff --git a/img/logo.png b/img/logo.png
new file mode 100644
index 0000000..5555555
Binary files /dev/null and b/img/logo.png differ
"""

CONFIG = """---
project_name: Demo
base_branch: main
modules: [{"name": "core", "paths": ["src/app"]}, {"name": "web", "paths": ["src/web"]}]
---
# Demo context

## Invariants

1. **Sentinel at index 0**: Index 0 is reserved and never holds data; iterations use `> 0`.
   Violation: reads garbage.
2. **Allocation-free onEvent**: `Dispatcher#onEvent` runs ~50 M times/day and allocates nothing. Violation: G1 mixed collections every minute.

Prose that is not an invariant.
3. **No violation clause**: rule text only
"""

JAVA = """package app;

public class Orders {
    private static final int LIMIT = 3;

    public int total(List<Order> orders, boolean rush, int a, int b, int c) {
        int sum = 0;
        for (Order o : orders) {
            if (o.isOpen()) {
                if (o.total() > 7) {
                    if (rush) {
                        if (o.priority() > 2) {
                            sum += 42;
                        }
                    }
                }
            }
        }
        try {
            save(sum);
        } catch (IOException e) {
        }
        render(sum, true);
        // int old = sum * 2;
        // save(old);
        return sum; // TODO drop the magic
    }
}
"""

PYTHON = """import json


def total(orders, rush, a, b, c):
    total = 0
    for o in orders:
        if o.open:
            if o.total > 7:
                if rush:
                    if o.priority > 2:
                        total += 42
    try:
        save(total)
    except Exception:
        pass
    render(total, True)
    # old = total * 2
    # save(old)
    return total  # FIXME magic


def tiny(x):
    return x
"""

TYPESCRIPT = """export function total(orders: Order[], rush: boolean, a: number, b: number, c: number): number {
  let sum = 0;
  for (const o of orders) {
    if (o.open) {
      if (o.total > 7) {
        if (rush) {
          if (o.priority > 2) {
            sum += 42;
          }
        }
      }
    }
  }
  try {
    save(sum);
  } catch (e) {
  }
  render(sum, true);
  // const old = sum * 2;
  // save(old);
  return sum; // HACK
}
"""

GO = """package app

func (s *Service) Total(orders []Order, rush bool, a int, b int, c int) int {
	sum := 0
	for _, o := range orders {
		if o.Open {
			if o.Total > 7 {
				if rush {
					if o.Priority > 2 {
						sum += 42
					}
				}
			}
		}
	}
	err := save(sum)
	if err != nil {
	}
	render(sum, true)
	// old := sum * 2
	// save(old)
	return sum // TODO
}
"""

RUST = """pub fn total(orders: &[Order], rush: bool, a: i32, b: i32, c: i32) -> i32 {
    let mut sum = 0;
    for o in orders {
        if o.open {
            if o.total > 7 {
                if rush {
                    if o.priority > 2 {
                        sum += 42;
                    }
                }
            }
        }
    }
    let _ = save(sum);
    render(sum, true);
    // let old = sum * 2;
    // save(old);
    sum // XXX
}
"""

SOURCES = {"java": ("src/Orders.java", JAVA), "python": ("src/orders.py", PYTHON), "typescript": ("src/orders.ts", TYPESCRIPT),
           "go": ("src/orders.go", GO), "rust": ("src/orders.rs", RUST)}


def card(rule_id, domain, triggers, severity="major", scope="file", kind="mechanical"):
    """A universal card's index record, as cardlib.read_card returns it for the craft-cards directory."""
    return {"rule_id": rule_id, "path": f"/cards/{rule_id.lower()}.md", "title": rule_id, "domain": domain,
            "step": ["implement"], "applies_to": ["universal"], "triggers": triggers, "scope": scope,
            "check_kind": kind, "severity_default": severity, "corpus": "craft-cards"}


def fake_file(path, n_lines, text="x = y;", kind="source", language="python"):
    return {"path": path, "language": language, "kind": kind, "status": "modified", "removed_lines": 0, "binary": False,
            "hunks": [{"start": 1, "base_start": 1, "lines": [{"no": i + 1, "text": text} for i in range(n_lines)], "signals": {}}],
            "added_lines": n_lines, "signals": {"test_file": kind == "test", "added_file": False, "duplicate_block": 0}}


def whole_file_record(path, text, language):
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    hunk = {"start": 1, "base_start": 0, "lines": [{"no": i + 1, "text": l} for i, l in enumerate(lines)]}
    return {"path": path, "language": language, "kind": "source", "status": "added", "removed_lines": 0, "binary": False,
            "hunks": [hunk], "added_lines": len(lines), "signals": {"test_file": False, "added_file": True, "duplicate_block": 0}}, lines


class ParseDiff(unittest.TestCase):
    def test_hunks_statuses_and_binary(self):
        files = sc.parse_diff(DIFF)
        self.assertEqual([f["path"] for f in files], ["src/app/cache.py", "src/web/api.ts", "img/logo.png"])
        cache = files[0]
        self.assertEqual(cache["status"], "modified")
        self.assertEqual(len(cache["hunks"]), 2)
        self.assertEqual(cache["hunks"][0]["start"], 11)
        self.assertEqual(cache["hunks"][0]["base_start"], 10)
        self.assertEqual([l["no"] for l in cache["hunks"][0]["lines"]], [11, 12])
        self.assertEqual(cache["hunks"][1]["lines"][0], {"no": 32, "text": "    new line"})
        self.assertEqual(cache["added_lines"], 3)
        self.assertEqual(cache["removed_lines"], 1)
        self.assertEqual(files[1]["status"], "added")
        self.assertEqual(files[1]["added_lines"], 3)
        self.assertTrue(files[2]["binary"])


class LanguagesAndDenyList(unittest.TestCase):
    def test_language_and_kind(self):
        self.assertEqual(sc.language_of("a/b.java"), "java")
        self.assertEqual(sc.language_of("a/b.py"), "python")
        self.assertEqual(sc.language_of("a/b.tsx"), "typescript")
        self.assertEqual(sc.language_of("a/b.go"), "go")
        self.assertEqual(sc.language_of("a/b.rs"), "rust")
        self.assertIsNone(sc.language_of("a/b.unknownext"))
        self.assertEqual(sc.kind_of("src/x_test.go", "go"), "test")
        self.assertEqual(sc.kind_of("tests/test_x.py", "python"), "test")
        self.assertEqual(sc.kind_of("src/main/java/OrdersTest.java", "java"), "test")
        self.assertEqual(sc.kind_of("src/x.spec.ts", "typescript"), "test")
        self.assertEqual(sc.kind_of("src/x.py", "python"), "source")
        self.assertEqual(sc.kind_of("pom.xml", "xml"), "build")
        self.assertEqual(sc.kind_of("config/app.yaml", "yaml"), "config")
        self.assertEqual(sc.kind_of("README.md", "markdown"), "docs")

    def test_deny_reasons(self):
        self.assertEqual(sc.deny_reason("vendor/lib.go", "package lib"), "vendored")
        self.assertEqual(sc.deny_reason("web/node_modules/x/index.js", "x"), "vendored")
        self.assertEqual(sc.deny_reason("package-lock.json", "{}"), "lock")
        self.assertEqual(sc.deny_reason("api_pb2.py", "x"), "generated")
        self.assertEqual(sc.deny_reason("gen/model.go", "// Code generated by protoc. DO NOT EDIT.\npackage gen"), "generated")
        self.assertEqual(sc.deny_reason("app.min.js", "x"), "generated")
        self.assertEqual(sc.deny_reason("bundle.js", "x" * 900 + "\n" + "y" * 900), "minified")
        self.assertEqual(sc.deny_reason("data.bin.weird", "x"), "unknown-language")
        self.assertIsNone(sc.deny_reason("src/app.py", "import os\n"))


class Signals(unittest.TestCase):
    def signals_for(self, language):
        path, text = SOURCES[language]
        rec, lines = whole_file_record(path, text, language)
        return sc.hunk_signals(lines, rec["hunks"][0], language, "source")

    def test_every_signal_in_every_language(self):
        for language in SOURCES:
            with self.subTest(language=language):
                sig = self.signals_for(language)
                self.assertGreaterEqual(sig.get("deep_nesting", 0), 4, sig)
                self.assertEqual(sig.get("many_parameters"), 5, sig)
                self.assertEqual(sig.get("boolean_argument"), 1, sig)
                self.assertEqual(sig.get("empty_handler"), 1, sig)
                self.assertGreaterEqual(sig.get("magic_number", 0), 2, sig)   # 7 and 42; 2 and 3 (the constant) do not count
                self.assertEqual(sig.get("commented_out_code"), 1, sig)
                self.assertEqual(sig.get("todo_marker"), 1, sig)
                self.assertNotIn("long_routine", sig)

    def test_long_routine_and_no_false_signals(self):
        body = "\n".join(f"    x{i} = {i % 2}" for i in range(50))
        text = f"def big(a):\n{body}\n    return a\n"
        rec, lines = whole_file_record("src/big.py", text, "python")
        sig = sc.hunk_signals(lines, rec["hunks"][0], "python", "source")
        self.assertEqual(sig.get("long_routine"), 52)
        self.assertNotIn("deep_nesting", sig)
        self.assertNotIn("many_parameters", sig)
        self.assertNotIn("boolean_argument", sig)
        self.assertNotIn("empty_handler", sig)
        self.assertNotIn("magic_number", sig)

    def test_long_routine_brace(self):
        body = "\n".join(f"        int x{i} = {i % 2};" for i in range(45))
        text = f"class A {{\n    void big(int a) {{\n{body}\n    }}\n}}\n"
        rec, lines = whole_file_record("src/A.java", text, "java")
        sig = sc.hunk_signals(lines, rec["hunks"][0], "java", "source")
        self.assertEqual(sig.get("long_routine"), 47)

    def test_a_brace_routine_ends_at_its_own_brace_when_the_line_past_the_window_closes_a_block(self):
        # The search for the body's brace reads twelve lines from the signature; line 13 closes the loop.
        statements = "\n".join(f"  const x{n} = {n}" for n in range(7))
        text = (f"function lanes(items) {{\n  let next = 0\n{statements}\n  while (next < items.length) {{\n    next++\n    log(next)\n  }}\n"
                "  return next\n}\n\nfunction after() {\n  return 0\n}\n")
        lines = text.splitlines()
        self.assertEqual(lines[12], "  }")
        self.assertEqual(sc.routines_of(lines, "javascript"), [(0, 14, 0), (16, 18, 16)])

    def test_magic_number_skips_tests_constants_and_allowed_values(self):
        rec, lines = whole_file_record("src/t.py", "LIMIT = 42\nx = 0\ny = 1\nz = 100\nw = 2\n", "python")
        self.assertNotIn("magic_number", sc.hunk_signals(lines, rec["hunks"][0], "python", "source"))
        rec, lines = whole_file_record("tests/test_t.py", "assert f(3) == 99\n", "python")
        self.assertNotIn("magic_number", sc.hunk_signals(lines, rec["hunks"][0], "python", "test"))
        rec, lines = whole_file_record("src/t.py", "x = f(99)\n", "python")
        self.assertEqual(sc.hunk_signals(lines, rec["hunks"][0], "python", "source").get("magic_number"), 1)

    def test_boolean_argument_excludes_conditions_and_returns(self):
        for line in ("if (x == true) {", "return true;", "while (true) {", "flag = true;"):
            rec, lines = whole_file_record("src/A.java", line + "\n", "java")
            self.assertNotIn("boolean_argument", sc.hunk_signals(lines, rec["hunks"][0], "java", "source"), line)

    def test_empty_handler_shapes(self):
        cases = {"java": "try { a(); } catch (Exception e) {}\n", "python": "try:\n    a()\nexcept ValueError:\n    pass\n",
                 "typescript": "promise.catch((e) => {\n});\n", "go": "if err != nil {\n}\n", "rust": "let _ = save(x);\n"}
        for language, text in cases.items():
            rec, lines = whole_file_record(SOURCES[language][0], text, language)
            self.assertEqual(sc.hunk_signals(lines, rec["hunks"][0], language, "source").get("empty_handler"), 1, language)
        rec, lines = whole_file_record("src/a.py", "try:\n    a()\nexcept ValueError:\n    log.warning('x')\n", "python")
        self.assertNotIn("empty_handler", sc.hunk_signals(lines, rec["hunks"][0], "python", "source"))

    def test_duplicate_block_across_files(self):
        block = "\n".join(f"line{i} = compute({i})" for i in range(7))
        a, _ = whole_file_record("src/a.py", block + "\n", "python")
        b, _ = whole_file_record("src/b.py", block + "\n", "python")
        dup = sc.duplicate_blocks([a, b])
        self.assertGreaterEqual(dup["src/a.py"], 1)
        self.assertGreaterEqual(dup["src/b.py"], 1)
        c, _ = whole_file_record("src/c.py", "\n".join(f"other{i} = {i}" for i in range(7)) + "\n", "python")
        self.assertEqual(sc.duplicate_blocks([a, c])["src/c.py"], 0)


class TriggerSelection(unittest.TestCase):
    def setUp(self):
        self.files = sc.parse_diff(DIFF)[:2]
        for f in self.files:
            f["language"] = sc.language_of(f["path"])
            f["kind"] = "source"
            f["signals"] = {"test_file": False, "added_file": f["status"] == "added", "duplicate_block": 0}
            for h in f["hunks"]:
                h["signals"] = sc.hunk_signals([l["text"] for l in h["lines"]], h, f["language"], "source") if f["status"] == "added" else {}
        sc.assign_groups(self.files, [])

    def test_pattern_matches_hunks_only(self):
        log = sc.Log()
        jobs = sc.build_jobs([card("DSN-01", "design", [r"not in .*\[\w+\] = "])], self.files, [], 400, 96, log)
        self.assertEqual(len(jobs), 1)
        job = jobs[0]
        self.assertEqual(job["id"], "DSN-01:all")
        self.assertEqual([sf["path"] for sf in job["slice"]["files"]], ["src/app/cache.py"])
        self.assertEqual(job["slice"]["files"][0]["hunks"], [0])
        self.assertEqual(job["slice"]["files"][0]["matched"]["patterns"], [r"not in .*\[\w+\] = "])

    def test_signal_trigger_selects_the_hunk_carrying_it(self):
        jobs = sc.build_jobs([card("CODE-07", "code", ["signal:boolean_argument"])], self.files, [], 400, 96, sc.Log())
        self.assertEqual(len(jobs), 1)
        self.assertEqual([sf["path"] for sf in jobs[0]["slice"]["files"]], ["src/web/api.ts"])
        self.assertEqual(jobs[0]["slice"]["files"][0]["matched"]["signals"], ["boolean_argument"])

    def test_file_signal_trigger(self):
        jobs = sc.build_jobs([card("DSN-02", "design", ["signal:added_file"])], self.files, [], 400, 96, sc.Log())
        self.assertEqual([sf["path"] for sf in jobs[0]["slice"]["files"]], ["src/web/api.ts"])

    def test_no_match_no_job(self):
        self.assertEqual(sc.build_jobs([card("INP-01", "input", [r"executeQuery\("])], self.files, [], 400, 96, sc.Log()), [])

    def test_empty_triggers_match_every_file(self):
        jobs = sc.build_jobs([card("DOC-01", "docs", [])], self.files, [], 400, 96, sc.Log())
        self.assertEqual(len(jobs[0]["slice"]["files"]), 2)
        self.assertEqual(jobs[0]["slice"]["files"][0]["hunks"], [0, 1])


def language_card(rule_id, triggers, applies_to, severity="major"):
    """A card of the language corpus applies_to[0] names, from the directory that corpus ships in."""
    rec = card(rule_id, "errors", triggers, severity)
    rec["applies_to"] = list(applies_to)
    rec["corpus"] = f"craft-cards-{applies_to[0]}"
    return rec


class LanguageDispatch(unittest.TestCase):
    def setUp(self):
        self.py = fake_file("src/app/cache.py", 2, "print(value)", language="python")
        self.ts = fake_file("src/web/api.ts", 2, "print(value)", language="typescript")
        self.pyproject = fake_file("pyproject.toml", 1, "print = 'value'", kind="build", language="toml")
        sc.assign_groups([self.py, self.ts, self.pyproject], [])

    def job_paths(self, rec, files):
        jobs = sc.build_jobs([rec], files, [], 400, 96, sc.Log())
        return [sf["path"] for j in jobs for sf in j["slice"]["files"]]

    def test_a_python_card_runs_on_python_files_only(self):
        self.assertEqual(self.job_paths(language_card("PY-01", [r"print\("], ("python",)), [self.py, self.ts, self.pyproject]),
                         ["src/app/cache.py"])

    def test_a_python_build_config_card_also_runs_on_build_files(self):
        rec = language_card("PY-02", [r"print"], ("python", "build-config"))
        self.assertEqual(self.job_paths(rec, [self.py, self.ts, self.pyproject]), ["src/app/cache.py", "pyproject.toml"])

    def test_a_universal_card_runs_on_every_language(self):
        self.assertEqual(self.job_paths(card("ERR-01", "errors", [r"print\("]), [self.py, self.ts]),
                         ["src/app/cache.py", "src/web/api.ts"])


class JavaDispatch(unittest.TestCase):
    def setUp(self):
        self.java = fake_file("src/main/java/App.java", 2, "print(value);", language="java")
        self.py = fake_file("src/app/cache.py", 2, "print(value)", language="python")
        self.pom = fake_file("pom.xml", 1, "<print>value</print>", kind="build", language="xml")
        sc.assign_groups([self.java, self.py, self.pom], [])

    def job_paths(self, rec):
        jobs = sc.build_jobs([rec], [self.java, self.py, self.pom], [], 400, 96, sc.Log())
        return [sf["path"] for j in jobs for sf in j["slice"]["files"]]

    def test_a_java_card_runs_on_java_files_only(self):
        self.assertEqual(self.job_paths(language_card("JAVA-01", [r"print"], ("java",))), ["src/main/java/App.java"])

    def test_a_java_build_config_card_also_runs_on_the_pom(self):
        self.assertEqual(self.job_paths(language_card("JAVA-02", [r"print"], ("java", "build-config"))),
                         ["src/main/java/App.java", "pom.xml"])


class SlicesAndCap(unittest.TestCase):
    def test_split_when_over_line_budget(self):
        files = [fake_file(f"src/{d}/f{i}.py", 150, "foo();") for i, d in enumerate(["a", "b", "c"])]
        sc.assign_groups(files, [])
        log = sc.Log()
        jobs = sc.build_jobs([card("PRF-01", "performance", [r"foo\("])], files, [], 400, 96, log)
        self.assertEqual(sorted(j["id"] for j in jobs), ["PRF-01:src/a", "PRF-01:src/b", "PRF-01:src/c"])
        self.assertTrue(any("split into 3" in l for l in log.lines))

    def test_modules_and_tests_drive_grouping(self):
        files = [fake_file("src/app/deep/a.py", 1), fake_file("src/web/b.py", 1), fake_file("lib/other/c.py", 1),
                 fake_file("src/app/tests/test_a.py", 1, kind="test")]
        sc.assign_groups(files, [{"name": "kernel", "paths": ["src/app"]}])
        self.assertEqual([f["group"] for f in files], ["kernel", "src/web", "lib/other", "tests:kernel"])

    def test_logic_slices_between_three_and_eight(self):
        files = [fake_file(f"src/p{i}/f.py", 1) for i in range(12)]
        sc.assign_groups(files, [])
        log = sc.Log()
        slices = sc.build_slices(files, log)
        self.assertLessEqual(len(slices), 8)
        self.assertGreaterEqual(len(slices), 3)
        self.assertEqual(sum(len(s["files"]) for s in slices), 12)
        self.assertTrue(any("merged" in l for l in log.lines))

    def test_logic_slices_split_single_directory(self):
        files = [fake_file(f"src/core/{sub}/f{i}.py", 1) for i, sub in enumerate(["a", "a", "b", "b", "c", "c"])]
        sc.assign_groups(files, [])
        slices = sc.build_slices(files, sc.Log())
        self.assertGreaterEqual(len(slices), 3)
        self.assertEqual(sum(len(s["files"]) for s in slices), 6)

    def test_fewer_than_three_files_one_slice_each(self):
        files = [fake_file("a.py", 1), fake_file("b.py", 1)]
        sc.assign_groups(files, [])
        self.assertEqual([s["files"] for s in sc.build_slices(files, sc.Log())], [["a.py"], ["b.py"]])

    def test_cap_merges_then_drops_with_log(self):
        files = [fake_file(f"src/{d}/f.py", 300, "foo();") for d in ["a", "b", "c"]]
        sc.assign_groups(files, [])
        cards = [card("PRF-01", "performance", [r"foo\("]), card("CODE-01", "code", [r"foo\("], "suggestion"),
                 card("CODE-02", "code", [r"foo\("], "minor"), card("ERR-01", "errors", [r"foo\("], "major")]
        log = sc.Log()
        jobs = sc.build_jobs(cards, files, [], 400, 2, log)
        self.assertEqual(len(jobs), 2)
        self.assertEqual({j["rule_id"] for j in jobs}, {"ERR-01", "PRF-01"})
        self.assertTrue(any("merged 3 jobs of PRF-01" in l for l in log.lines))
        self.assertTrue(any("dropped job CODE-01:all (suggestion" in l for l in log.lines))
        self.assertTrue(any("dropped job CODE-02:all (minor" in l for l in log.lines))

    def test_cap_never_drops_major_silently(self):
        files = [fake_file("a.py", 1, "foo();")]
        sc.assign_groups(files, [])
        cards = [card(f"ERR-0{i}", "errors", [r"foo\("], "major") for i in range(1, 5)]
        log = sc.Log()
        self.assertEqual(len(sc.build_jobs(cards, files, [], 400, 2, log)), 4)
        self.assertTrue(any("exceeded by 2" in l for l in log.lines))

    def test_the_cap_holds_per_corpus(self):
        files = [fake_file("src/d.py", 1, "bar();"), fake_file("src/App.java", 1, "bar();", language="java")]
        sc.assign_groups(files, [])
        cards = [card("CODE-01", "code", [r"bar\("], "suggestion"), card("CODE-02", "code", [r"bar\("], "suggestion"),
                 language_card("JAVA-01", [r"bar\("], ("java",), "suggestion"),
                 language_card("JAVA-02", [r"bar\("], ("java",), "suggestion")]
        log = sc.Log()
        jobs = sc.build_jobs(cards, files, [], 400, 2, log)
        self.assertEqual([j["id"] for j in jobs], ["CODE-01:all", "CODE-02:all", "JAVA-01:all", "JAVA-02:all"])
        self.assertEqual([line for line in log.lines if line.startswith("cap")], [])

    def test_a_corpus_over_the_cap_is_merged_then_dropped_alone(self):
        files = [fake_file(f"src/{d}/f.py", 300, "foo();") for d in ["a", "b", "c"]]
        files += [fake_file("src/d.py", 1, "bar();"), fake_file("src/App.java", 1, "bar();", language="java")]
        sc.assign_groups(files, [])
        cards = [card("PRF-01", "performance", [r"foo\("]), card("CODE-01", "code", [r"bar\("], "suggestion"),
                 card("CODE-02", "code", [r"bar\("], "minor"), language_card("JAVA-01", [r"bar\("], ("java",), "suggestion")]
        log = sc.Log()
        jobs = sc.build_jobs(cards, files, [], 400, 2, log)
        self.assertEqual([j["id"] for j in jobs], ["PRF-01:all", "CODE-02:all", "JAVA-01:all"])
        self.assertEqual([line for line in log.lines if line.startswith("cap")],
                         ["cap 2 (craft-cards): merged 3 jobs of PRF-01 back into one",
                          "cap 2 (craft-cards): dropped job CODE-01:all (suggestion, 2 lines)"])

    def test_a_dropped_job_is_recorded_for_the_report(self):
        files = [fake_file("src/d.py", 1, "bar();")]
        sc.assign_groups(files, [])
        cards = [card("CODE-01", "code", [r"bar\("], "suggestion"), card("CODE-02", "code", [r"bar\("], "minor"),
                 card("ERR-01", "errors", [r"bar\("], "major")]
        dropped = []
        jobs = sc.build_jobs(cards, files, [], 400, 2, sc.Log(), dropped=dropped)
        self.assertEqual([j["id"] for j in jobs], ["CODE-02:all", "ERR-01:all"])
        self.assertEqual(dropped, [{"id": "CODE-01:all", "rule_id": "CODE-01", "severity": "suggestion",
                                    "added_lines": 1, "group": "craft-cards"}])

    def test_an_overflowing_corpus_keeps_every_meta_job_on_a_changed_config(self):
        files = [fake_file(f"src/{d}/f.py", 300, "foo();") for d in ["a", "b", "c"]] + [fake_file("src/d.py", 1, "bar();")]
        sc.assign_groups(files, [])
        changed = {"status": "modified", "removed_lines": 0,
                   "hunks": [{"start": 5, "base_start": 4, "lines": [{"no": 5, "text": "2. **No sleeps**: tests poll."}]}]}
        config = sc.config_file_record(".claude/software-craft/config.md", "", changed)
        cards = [card("PRF-01", "performance", [r"foo\("]), card("CODE-01", "code", [r"bar\("], "suggestion"),
                 card("CODE-02", "code", [r"bar\("], "minor"), card("META-01", "meta", [], "minor"),
                 card("META-02", "meta", [], "minor")]
        log = sc.Log()
        jobs = sc.build_jobs(cards, files, [], 400, 2, log, config_files=[config])
        self.assertEqual([j["id"] for j in jobs], ["PRF-01:all", "CODE-02:all", "META-01:all", "META-02:all"])
        self.assertEqual([line for line in log.lines if line.startswith("cap")],
                         ["cap 2 (craft-cards): merged 3 jobs of PRF-01 back into one",
                          "cap 2 (craft-cards): dropped job CODE-01:all (suggestion, 1 lines)"])


class ConfigParsing(unittest.TestCase):
    def test_frontmatter_modules_and_invariants(self):
        fm, body = sc.parse_config(CONFIG)
        self.assertEqual(fm["project_name"], "Demo")
        self.assertEqual(sc.parse_modules(fm), [{"name": "core", "paths": ["src/app"]}, {"name": "web", "paths": ["src/web"]}])
        cards = sc.parse_invariants(body)
        self.assertEqual([c["rule_id"] for c in cards], ["PROJ-1", "PROJ-2", "PROJ-3"])
        self.assertEqual(cards[0]["validator"], "reads garbage.")
        self.assertIn("50 M", cards[1]["rationale"])
        self.assertTrue(cards[2]["validator"].startswith("The diff shows the forbidden state of"))

    def test_malformed_config_is_tolerated(self):
        fm, body = sc.parse_config("no frontmatter here\n1. **X**: y. Violation: z.")
        self.assertEqual(fm, {})
        self.assertEqual(len(sc.parse_invariants(body)), 1)


class Candidates(unittest.TestCase):
    def test_named_hits(self):
        text = ["def names(self) -> list[str]:", "    if not self.ok:", "        return None", "    print('x')",
                "    render(a, True)", "    try:", "        a()", "    except Exception:", "        pass", "    # x = 1", "    # y = f(2)", "    return []  # TODO later"]
        f = {"path": "src/a.py", "language": "python", "kind": "source",
             "hunks": [{"start": 1, "lines": [{"no": i + 1, "text": t} for i, t in enumerate(text)]}]}
        ids = [(c["id"], c["line"]) for c in sc.find_candidates([f], {"src/a.py": text}, sc.Log())]
        self.assertIn(("null-for-collection", 3), ids)
        self.assertIn(("print-in-production", 4), ids)
        self.assertIn(("boolean-argument", 5), ids)
        self.assertIn(("empty-handler", 8), ids)
        self.assertIn(("commented-out-code", 10), ids)
        self.assertIn(("todo-marker", 12), ids)
        self.assertTrue(all(c["status"] == "needs_verification" for c in sc.find_candidates([f], {"src/a.py": text}, sc.Log())))


JAVA_HITS = ['DateFormat format = new SimpleDateFormat("yyyy-MM-dd");', "error.printStackTrace();",
             "try { run(); } catch (Exception e) {}"]
JAVA_IDS = {c["id"] for c in sc.LANGUAGE_CANDIDATES["java"]}


class LanguageCandidates(unittest.TestCase):
    def candidates(self, path, language, log):
        f = {"path": path, "language": language, "kind": "source",
             "hunks": [{"start": 1, "lines": [{"no": i + 1, "text": t} for i, t in enumerate(JAVA_HITS)]}]}
        return sc.find_candidates([f], {path: JAVA_HITS}, log)

    def test_java_heuristics_name_their_hits_in_a_java_file(self):
        found = [(c["id"], c["line"], c["rule_id"]) for c in self.candidates("src/App.java", "java", sc.Log()) if c["id"] in JAVA_IDS]
        self.assertEqual(found, [("simple-date-format", 1, "JAVA-116"), ("print-stack-trace", 2, "JAVA-183"), ("empty-catch", 3, "JAVA-183")])

    def test_java_heuristics_skip_a_file_of_another_language(self):
        ids = {c["id"] for c in self.candidates("src/app.py", "python", sc.Log())}
        self.assertEqual(ids & JAVA_IDS, set())

    def test_a_heuristic_that_raises_counts_as_no_hit_and_is_logged(self):
        log = sc.Log()
        boom = {"id": "boom", "rule_id": "", "test": lambda line, ctx: 1 / 0}
        with mock.patch.dict(sc.LANGUAGE_CANDIDATES, {"java": [boom]}):
            found = [c for c in self.candidates("src/App.java", "java", log) if c["id"] == "boom"]
        self.assertEqual(found, [])
        self.assertIn("candidate heuristic boom raised on src/App.java:1: ZeroDivisionError: division by zero", log.lines)


def run_plan(repo, cards_args, *extra):
    """Run the pre-pass on the repository; return its exit status, plan.json and plan.log."""
    rc = sc.main([*cards_args, "--repo", repo, *extra])
    with open(os.path.join(repo, "craft", "plan.json")) as fh:
        plan = json.load(fh)
    with open(os.path.join(repo, "craft", "plan.log")) as fh:
        log = fh.read()
    return rc, plan, log


def commit_all(repo, message):
    """Stage every change in the repository and commit it as the test author."""
    env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@x", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@x",
           "PATH": os.environ["PATH"], "HOME": repo}
    subprocess.run(["git", "-C", repo, "add", "."], check=True, env=env)
    subprocess.run(["git", "-C", repo, "commit", "-q", "-m", message], check=True, env=env)


def make_repo(tmp, with_change=True, leave_uncommitted=False):
    subprocess.run(["git", "init", "-q", "-b", "main", tmp], check=True)
    src = os.path.join(tmp, "src", "app")
    os.makedirs(src)
    os.makedirs(os.path.join(tmp, ".claude", "software-craft"))
    with open(os.path.join(src, "cache.py"), "w") as h:
        h.write("class Cache:\n    pass\n")
    with open(os.path.join(tmp, ".claude", "software-craft", "config.md"), "w") as h:
        h.write(CONFIG)
    with open(os.path.join(tmp, "vendor", "lib.js") if os.makedirs(os.path.join(tmp, "vendor"), exist_ok=True) is None else "", "w") as h:
        h.write("var x = 1;\n")
    commit_all(tmp, "base")
    if with_change:
        with open(os.path.join(src, "cache.py"), "w") as h:
            h.write("class Cache:\n    def get(self, key):\n        if key not in self.store: self.store[key] = load(key)\n        return self.store[key]\n")
        with open(os.path.join(src, "new_module.go"), "w") as h:
            h.write("package app\n\nfunc Render(sum int) {\n\trender(sum, true)\n}\n")
        with open(os.path.join(tmp, "vendor", "lib.js"), "w") as h:
            h.write("var x = 2;\n")
    else:
        with open(os.path.join(tmp, "README.md"), "w") as h:
            h.write("docs only\n")
    if not leave_uncommitted:
        commit_all(tmp, "head")


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.cards = os.path.join(self.tmp, "cards")
        os.makedirs(self.cards)
        with open(os.path.join(self.cards, "dsn-01--x.md"), "w") as h:
            h.write("---\ntitle: T\nrule_id: DSN-01\ndomain: design\nstep: [implement]\napplies_to: [universal]\n"
                    "triggers: ['not in .*\\[\\w+\\] = ']\nscope: file\ncheck_kind: semantic\nseverity_default: major\n---\n# T\n")
        with open(os.path.join(self.cards, "code-07--x.md"), "w") as h:
            h.write("---\ntitle: B\nrule_id: CODE-07\ndomain: code\nstep: [implement]\napplies_to: [universal]\n"
                    "triggers: ['signal:boolean_argument']\nscope: hunk\ncheck_kind: mechanical\nseverity_default: minor\n---\n# B\n")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def plan_of(self, repo, *extra):
        return run_plan(repo, ["--cards-dir", self.cards], *extra)

    def test_committed_mode(self):
        repo = os.path.join(self.tmp, "repo")
        make_repo(repo)
        rc, plan, log = self.plan_of(repo, "--diff-ref", "HEAD~1..HEAD")
        self.assertEqual(rc, 0)
        inv = plan["inventory"]
        self.assertEqual(inv["mode"], "committed")
        self.assertEqual(inv["size_class"], "SMALL")
        self.assertEqual({f["path"]: f["language"] for f in inv["files"]}, {"src/app/cache.py": "python", "src/app/new_module.go": "go"})
        self.assertEqual([s["path"] for s in inv["skipped"]], ["vendor/lib.js"])
        self.assertEqual(inv["config"]["project_name"], "Demo")
        self.assertEqual(sorted(j["id"] for j in plan["jobs"]), ["CODE-07:all", "DSN-01:all"])
        self.assertEqual([c["rule_id"] for c in plan["project_cards"]["cards"]], ["PROJ-1", "PROJ-2", "PROJ-3"])
        self.assertEqual(len(plan["slices"]), 2)
        go = next(f for f in inv["files"] if f["path"].endswith(".go"))
        self.assertTrue(go["signals"]["added_file"])
        self.assertEqual(go["hunks"][0]["signals"].get("boolean_argument"), 1)
        self.assertIn("skipped vendor/lib.js: vendored", log)
        self.assertEqual([c["id"] for c in plan["candidates"]], ["boolean-argument"])

    def test_worktree_mode_sees_uncommitted_and_untracked(self):
        repo = os.path.join(self.tmp, "repo2")
        make_repo(repo, leave_uncommitted=True)
        rc, plan, log = self.plan_of(repo)
        self.assertEqual(rc, 0)
        inv = plan["inventory"]
        self.assertEqual(inv["mode"], "worktree")
        self.assertEqual(inv["head_sha"], "worktree")
        self.assertTrue(inv["diff_ref"].endswith("...worktree"))
        self.assertEqual({f["path"]: f["status"] for f in inv["files"]}, {"src/app/cache.py": "modified", "src/app/new_module.go": "added"})
        self.assertEqual(sorted(j["id"] for j in plan["jobs"]), ["CODE-07:all", "DSN-01:all"])
        # the tree is untouched: nothing staged by the pre-pass
        status = subprocess.run(["git", "-C", repo, "status", "--porcelain"], capture_output=True, text=True).stdout
        self.assertIn("?? src/app/new_module.go", status)
        self.assertNotIn("A  src/app/new_module.go", status)

    def write_python_cards(self, rule_id="PY-01"):
        python_dir = os.path.join(self.tmp, "cards-python")
        os.makedirs(python_dir, exist_ok=True)
        with open(os.path.join(python_dir, f"{rule_id.lower()}--x.md"), "w") as h:
            h.write(f"---\ntitle: P\nrule_id: {rule_id}\ndomain: errors\nstep: [implement]\napplies_to: [python]\n"
                    "triggers: ['render|load']\nscope: hunk\ncheck_kind: semantic\nseverity_default: minor\n---\n# P\n")
        return python_dir

    def test_two_cards_dirs_load_both(self):
        repo = os.path.join(self.tmp, "repo4")
        make_repo(repo)
        python_dir = self.write_python_cards()
        rc, plan, log = self.plan_of(repo, "--cards-dir", python_dir, "--diff-ref", "HEAD~1..HEAD")
        self.assertEqual(rc, 0)
        self.assertEqual(sorted(j["id"] for j in plan["jobs"]), ["CODE-07:all", "DSN-01:all", "PY-01:all"])
        self.assertEqual(sorted(c["rule_id"] for c in plan["cards"]), ["CODE-07", "DSN-01", "PY-01"])
        python_job = next(j for j in plan["jobs"] if j["rule_id"] == "PY-01")
        self.assertEqual([f["path"] for f in python_job["slice"]["files"]], ["src/app/cache.py"])

    def test_each_card_records_the_directory_it_comes_from(self):
        repo = os.path.join(self.tmp, "repo6")
        make_repo(repo)
        python_dir = self.write_python_cards()
        _rc, plan, _log = self.plan_of(repo, "--cards-dir", python_dir, "--diff-ref", "HEAD~1..HEAD")
        self.assertEqual({c["rule_id"]: c["corpus"] for c in plan["cards"]},
                         {"CODE-07": "cards", "DSN-01": "cards", "PY-01": "cards-python"})

    def test_a_rule_id_in_two_cards_dirs_stops_the_run(self):
        repo = os.path.join(self.tmp, "repo5")
        make_repo(repo)
        python_dir = self.write_python_cards()
        shutil.copy(os.path.join(self.cards, "dsn-01--x.md"), os.path.join(python_dir, "dsn-01--x.md"))
        with self.assertRaises(SystemExit) as raised:
            sc.main(["--cards-dir", self.cards, "--cards-dir", python_dir, "--repo", repo, "--diff-ref", "HEAD~1..HEAD"])
        self.assertIn("duplicate rule_id DSN-01", str(raised.exception.code))

    def test_empty_diff(self):
        repo = os.path.join(self.tmp, "repo3")
        make_repo(repo, with_change=False)
        rc, plan, log = self.plan_of(repo, "--diff-ref", "HEAD~1..HEAD")
        self.assertEqual(rc, 0)   # README.md is a docs file with one added line: reviewable
        self.assertEqual([f["kind"] for f in plan["inventory"]["files"]], ["docs"])
        rc, plan, log = self.plan_of(repo, "--diff-ref", "HEAD~1..HEAD", "--path-filter", "src")
        self.assertEqual(rc, 2)
        self.assertEqual(plan["inventory"]["files"], [])
        self.assertIsNone(plan["inventory"]["size_class"])
        self.assertEqual(plan["jobs"], [])
        self.assertIn("No reviewable changes in this scope", log)


META_CARD = ("---\ntitle: M\nrule_id: META-01\ndomain: meta\nstep: [review]\napplies_to: [prose]\n"
             "triggers: []\nscope: file\ncheck_kind: semantic\nseverity_default: minor\n---\n# M\n")
DOC_CARD = ("---\ntitle: D\nrule_id: DOC-01\ndomain: docs\nstep: [document]\napplies_to: [universal]\n"
            "triggers: []\nscope: file\ncheck_kind: semantic\nseverity_default: suggestion\n---\n# D\n")
CONFIG_REL = ".claude/software-craft/config.md"
ADDED_INVARIANT = "4. **No sleeps in tests**: a test polls with a deadline. Violation: a flaky build."
ADDED_LINE_NO = len(CONFIG.splitlines()) + 1


def append_invariant(repo):
    with open(os.path.join(repo, CONFIG_REL), "a", encoding="utf-8") as h:
        h.write(ADDED_INVARIANT + "\n")


class MetaRun(unittest.TestCase):
    """The META cards on config.md, beside a universal card whose empty trigger list matches every
    reviewed file, so a config.md treated as a reviewed file would show up in its job."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.cards = os.path.join(self.tmp, "cards")
        os.makedirs(self.cards)
        for name, text in (("meta-01--x.md", META_CARD), ("doc-01--x.md", DOC_CARD)):
            with open(os.path.join(self.cards, name), "w", encoding="utf-8") as h:
                h.write(text)
        self.repo = os.path.join(self.tmp, "repo")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def plan_of(self, *extra):
        return run_plan(self.repo, ["--cards-dir", self.cards], *extra)

    def slice_paths(self, plan, rule_id):
        return [[f["path"] for f in j["slice"]["files"]] for j in plan["jobs"] if j["rule_id"] == rule_id]

    def test_a_committed_config_change_is_read_by_the_meta_cards_alone(self):
        make_repo(self.repo)
        append_invariant(self.repo)
        commit_all(self.repo, "config")
        rc, plan, _log = self.plan_of("--diff-ref", "HEAD~2..HEAD")
        self.assertEqual(rc, 0)
        record = plan["inventory"]["config_file"]
        self.assertIn({"path": CONFIG_REL, "reason": "review config"}, plan["inventory"]["skipped"])
        self.assertEqual({k: v for k, v in record.items() if k != "hunks"},
                         {"path": CONFIG_REL, "language": "markdown", "kind": "config", "status": "modified",
                          "group": "(config)", "signals": {}, "added_lines": 1, "removed_lines": 0})
        self.assertEqual([(h["lines"], h["signals"]) for h in record["hunks"]],
                         [([{"no": ADDED_LINE_NO, "text": ADDED_INVARIANT}], {})])
        self.assertTrue(plan["meta_run"])
        self.assertEqual(self.slice_paths(plan, "META-01"), [[CONFIG_REL]])
        self.assertEqual(self.slice_paths(plan, "DOC-01"), [["src/app/cache.py", "src/app/new_module.go"]])

    def test_an_uncommitted_config_edit_is_read_by_the_meta_cards_alone(self):
        make_repo(self.repo, leave_uncommitted=True)
        append_invariant(self.repo)
        rc, plan, _log = self.plan_of()
        self.assertEqual(rc, 0)
        self.assertEqual(plan["inventory"]["mode"], "worktree")
        self.assertIn({"path": CONFIG_REL, "reason": "review config"}, plan["inventory"]["skipped"])
        self.assertEqual([h["lines"] for h in plan["inventory"]["config_file"]["hunks"]],
                         [[{"no": ADDED_LINE_NO, "text": ADDED_INVARIANT}]])
        self.assertTrue(plan["meta_run"])
        self.assertEqual(self.slice_paths(plan, "META-01"), [[CONFIG_REL]])
        self.assertEqual(self.slice_paths(plan, "DOC-01"), [["src/app/cache.py", "src/app/new_module.go"]])

    def test_a_diff_of_config_md_alone_plans_meta_jobs_and_no_logic_slice(self):
        make_repo(self.repo)
        append_invariant(self.repo)
        commit_all(self.repo, "config")
        rc, plan, log = self.plan_of("--diff-ref", "HEAD~1..HEAD")
        self.assertEqual(rc, 0)
        self.assertEqual(plan["inventory"]["files"], [])
        self.assertEqual([j["id"] for j in plan["jobs"]], ["META-01:all"])
        self.assertEqual(plan["slices"], [])
        self.assertNotIn("No reviewable changes in this scope", log)

    def test_the_meta_flag_reads_an_unchanged_config_whole(self):
        make_repo(self.repo)
        rc, plan, _log = self.plan_of("--diff-ref", "HEAD~1..HEAD", "--meta")
        self.assertEqual(rc, 0)
        self.assertTrue(plan["meta_run"])
        record = plan["inventory"]["config_file"]
        self.assertEqual(record["status"], "unchanged")
        self.assertEqual([(h["start"], h["lines"][-1]) for h in record["hunks"]],
                         [(1, {"no": ADDED_LINE_NO - 1, "text": CONFIG.splitlines()[-1]})])
        self.assertEqual(self.slice_paths(plan, "META-01"), [[CONFIG_REL]])

    def test_an_unchanged_config_without_the_flag_runs_no_meta_card(self):
        make_repo(self.repo)
        rc, plan, log = self.plan_of("--diff-ref", "HEAD~1..HEAD")
        self.assertEqual(rc, 0)
        self.assertFalse(plan["meta_run"])
        self.assertIsNone(plan["inventory"]["config_file"])
        self.assertEqual(self.slice_paths(plan, "META-01"), [])
        self.assertIn("META cards ['META-01'] not run: config.md unchanged and --meta not passed", log)

    def test_the_meta_flag_without_a_config_runs_no_meta_card(self):
        make_repo(self.repo)
        rc, plan, log = self.plan_of("--diff-ref", "HEAD~1..HEAD", "--meta", "--config", ".claude/software-craft/absent.md")
        self.assertEqual(rc, 0)
        self.assertFalse(plan["meta_run"])
        self.assertIn("META cards ['META-01'] not run: no config.md", log)


if __name__ == "__main__":
    unittest.main()


class ReviewOutputDenied(unittest.TestCase):
    def test_the_review_directory_is_skipped(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("sc", os.path.join(SCRIPTS, "static-craft.py"))
        sc = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(sc)
        self.assertEqual(sc.deny_reason("craft/plan.json", "{}"), "review output")
        self.assertEqual(sc.deny_reason("review/plan.json", "{}", "review"), "review output")
        self.assertIsNone(sc.deny_reason("src/app.py", "x = 1"))
