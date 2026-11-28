"""Tests of the two marker scripts: a marker written by one is classified by the other.

Run from the skill directory: python3 -m unittest discover -s maintenance/tests -q
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
sys.path.insert(0, SCRIPTS)
import scan_markers  # noqa: E402
import write_marker  # noqa: E402


def run(script, *args, cwd=None, stdin=""):
    return subprocess.run([sys.executable, os.path.join(SCRIPTS, script), *args], input=stdin,
                          capture_output=True, text=True, cwd=cwd)


class MarkerTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_write_then_scan_classifies_every_bucket(self):
        status = os.path.join(self.dir, "_status")
        self.assertEqual(run("write_marker.py", "--dir", status, "--id", "p1--a", "--status", "done", "--outputs", "a.md", stdin='{"n": 1}').returncode, 0)
        self.assertEqual(run("write_marker.py", "--dir", status, "--id", "p1--b", "--status", "partial", "--progress", "b1.md", stdin="{}").returncode, 0)
        self.assertEqual(run("write_marker.py", "--dir", status, "--id", "p1--c", "--status", "failed", "--error", "bad input", stdin="{}").returncode, 0)
        self.assertEqual(run("write_marker.py", "--dir", status, "--id", "p1--old", "--status", "done", stdin="{}").returncode, 0)
        with open(os.path.join(status, "p1.expected"), "w") as fh:
            fh.write("p1--a\np1--b\np1--c\np1--d\n")
        r = run("scan_markers.py", "--dir", status, "--expected", os.path.join(status, "p1.expected"), "--prefix", "p1--", "--json")
        self.assertEqual(r.returncode, 1)
        out = json.loads(r.stdout)
        self.assertEqual(out["done"], ["p1--a"])
        self.assertEqual(out["partial"], ["p1--b"])
        self.assertEqual(out["failed"], ["p1--c"])
        self.assertEqual(out["missing"], ["p1--d"])
        self.assertEqual(out["stale"], ["p1--old"])
        self.assertEqual(out["progress"]["p1--b"], ["b1.md"])
        with open(os.path.join(status, "p1--a.json")) as fh:
            self.assertEqual(json.load(fh)["summary"], {"n": 1})

    def test_marker_write_is_atomic_and_leaves_no_temp(self):
        status = os.path.join(self.dir, "_status")
        write_marker.main(["--dir", status, "--id", "x", "--status", "done", "--summary-file", os.devnull])
        self.assertEqual(sorted(os.listdir(status)), ["x.json"])

    def test_scan_rejects_bad_sha(self):
        r = run("write_marker.py", "--dir", self.dir, "--id", "x", "--status", "done", "--input-sha", "f=zz", stdin="{}")
        self.assertEqual(r.returncode, 2)


if __name__ == "__main__":
    unittest.main()
