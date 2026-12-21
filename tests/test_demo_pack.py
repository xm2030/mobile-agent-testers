"""scripts/demo_pack.py: only what the online demo needs leaves a run."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import demo_pack  # noqa: E402


class DemoPackTest(unittest.TestCase):
    def test_only_screens_traces_and_short_findings_are_copied(self):
        run = Path(tempfile.mkdtemp()) / "run"
        tester = run / "android-anna" / "results" / "anna"
        tester.mkdir(parents=True)
        (tester / "trace.json").write_text('{"schema": "ecr.trace/0", "steps": []}')
        for name in ("01.png", "01.xml", "01.saliency.json", "trace.params.json", "report.md", "actions.tsv", "tree-3.xml"):
            (tester / name).write_text("x")
        (tester / "findings.json").write_text(json.dumps({"score": 6, "issues": [
            {"title": "Cut text", "severity": "minor", "screens": ["01"], "steps": "private notes"}], "notes": "private"}))
        (run / "android-anna" / "results" / "agent-output.json").write_text("{}")
        out = Path(tempfile.mkdtemp()) / "demo-data"
        self.assertEqual(demo_pack.pack([run], out, "https://github.com/localsend/localsend"), 1)
        kept = out / "android-anna" / "results" / "anna"
        self.assertEqual(sorted(f.name for f in kept.iterdir()),
                         ["01.png", "01.saliency.json", "01.xml", "findings.json", "trace.json"])
        self.assertEqual(json.loads((kept / "findings.json").read_text()),
                         {"score": 6, "issues": [{"title": "Cut text", "severity": "minor", "screens": ["01"]}]})
        self.assertFalse(list(out.rglob("agent-output.json")))
        self.assertIn("localsend", (out / "SOURCE.md").read_text())
        self.assertEqual(json.loads((out / "demo.json").read_text())["name"], "localsend")

    def test_the_demo_is_titled_with_the_app(self):
        import dashboard
        root = Path(tempfile.mkdtemp())
        tester = root / "anna" / "results" / "anna"
        tester.mkdir(parents=True)
        (tester / "trace.json").write_text(json.dumps({"schema": "ecr.trace/0", "app": {"id": "x"}, "steps": []}))
        (root / "demo.json").write_text(json.dumps({"name": "LocalSend", "app": "https://github.com/localsend/localsend"}))
        out = Path(tempfile.mkdtemp())
        dashboard.export([root], out)
        run = json.loads((out / "api" / "run.json").read_text())
        self.assertEqual(run["appName"], "LocalSend")
        self.assertEqual(run["demoNote"], "Run it on your app")

    def test_existing_demo_data_is_kept_when_there_is_nothing_to_pack(self):
        root = Path(tempfile.mkdtemp())
        empty = root / "empty"
        empty.mkdir()
        out = root / "out"
        out.mkdir()
        (out / "keep.txt").write_text("x")
        rc = demo_pack.main([str(empty), "--app", "https://github.com/a/b", "--out", str(out)])
        self.assertEqual(rc, 1)
        self.assertTrue((out / "keep.txt").exists())

    def test_symlinks_and_directories_inside_run_are_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            outside = base / "outside"
            outside.mkdir()
            secret_xml = outside / "secret.xml"
            secret_xml.write_text("<secret>OUTSIDE-SECRET</secret>", encoding="utf-8")
            secret_findings = outside / "secret-findings.json"
            secret_findings.write_text(json.dumps({"score": 1, "issues": [{"title": "LEAKED-TITLE"}]}), encoding="utf-8")

            run = base / "run"
            tester = run / "android-anna" / "results" / "anna"
            tester.mkdir(parents=True)
            (tester / "trace.json").write_text('{"schema": "ecr.trace/0", "steps": []}', encoding="utf-8")
            (tester / "01.png").write_bytes(b"real-png")
            params = tester / "trace.params.json"
            params.write_text('{"TEXT_1": "S3cret-pass"}', encoding="utf-8")
            (tester / "02.png").symlink_to(params)
            (tester / "03.xml").symlink_to(secret_xml)
            (tester / "04.saliency.json").symlink_to(outside / "missing.json")
            (tester / "05.png").mkdir()
            (tester / "findings.json").symlink_to(secret_findings)

            out = base / "demo-data"
            self.assertEqual(demo_pack.pack([run], out, "https://github.com/localsend/localsend"), 1)
            kept = out / "android-anna" / "results" / "anna"
            self.assertEqual(sorted(f.name for f in kept.iterdir()), ["01.png", "trace.json"])
            for f in out.rglob("*"):
                if f.is_file():
                    data = f.read_bytes()
                    self.assertNotIn(b"S3cret-pass", data)
                    self.assertNotIn(b"OUTSIDE-SECRET", data)
                    self.assertNotIn(b"LEAKED-TITLE", data)

    def test_symlink_and_directory_traces_are_skipped_without_wiping_out(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            outside_trace = base / "secret-trace.json"
            outside_trace.write_text('{"schema": "ecr.trace/0", "steps": []}', encoding="utf-8")

            run = base / "run"
            linked = run / "android-linked" / "results" / "linked"
            linked.mkdir(parents=True)
            (linked / "trace.json").symlink_to(outside_trace)
            dir_trace = run / "android-dir" / "results" / "dir" / "trace.json"
            dir_trace.mkdir(parents=True)

            out = base / "out"
            out.mkdir()
            (out / "keep.txt").write_text("existing", encoding="utf-8")

            self.assertEqual(demo_pack.pack([run], out, "https://github.com/a/b"), 0)
            self.assertEqual((out / "keep.txt").read_text(encoding="utf-8"), "existing")

    def test_symlink_output_directory_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            run = base / "run"
            tester = run / "android-anna" / "results" / "anna"
            tester.mkdir(parents=True)
            (tester / "trace.json").write_text('{"schema": "ecr.trace/0", "steps": []}', encoding="utf-8")

            target = base / "real-target"
            target.mkdir()
            (target / "keep.txt").write_text("keep", encoding="utf-8")
            out_link = base / "out-link"
            out_link.symlink_to(target)

            with self.assertRaises(ValueError):
                demo_pack.pack([run], out_link, "https://github.com/a/b")
            rc = demo_pack.main([str(run), "--app", "https://github.com/a/b", "--out", str(out_link)])
            self.assertEqual(rc, 1)
            self.assertEqual((target / "keep.txt").read_text(encoding="utf-8"), "keep")

            dangling = base / "dangling-out"
            dangling.symlink_to(base / "does-not-exist")
            with self.assertRaises(ValueError):
                demo_pack.pack([run], dangling, "https://github.com/a/b")

    def test_symlinked_ancestor_directory_under_run_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            outside = base / "outside"
            outside.mkdir()
            (outside / "trace.json").write_text('{"schema": "ecr.trace/0", "steps": []}', encoding="utf-8")
            run = base / "run"
            run.mkdir()
            (run / "linked-dir").symlink_to(outside)
            self.assertIsNone(demo_pack._regular_under(run, run / "linked-dir" / "trace.json"))

    def test_findings_kept_handles_null_and_non_list_issues(self):
        self.assertEqual(demo_pack.findings_kept({"score": 7, "issues": None}),
                         {"score": 7, "issues": []})
        self.assertEqual(demo_pack.findings_kept({"issues": 123}),
                         {"issues": []})
        self.assertEqual(demo_pack.findings_kept({"issues": "not-a-list"}),
                         {"issues": []})

    def test_pack_handles_null_issues_in_findings(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            run = base / "run"
            tester = run / "android-anna" / "results" / "anna"
            tester.mkdir(parents=True)
            (tester / "trace.json").write_text('{"schema": "ecr.trace/0", "steps": []}', encoding="utf-8")
            (tester / "findings.json").write_text(json.dumps({"score": 7, "issues": None}), encoding="utf-8")

            out = base / "demo-data"
            self.assertEqual(demo_pack.pack([run], out, "https://github.com/localsend/localsend"), 1)
            kept = out / "android-anna" / "results" / "anna" / "findings.json"
            self.assertEqual(json.loads(kept.read_text(encoding="utf-8")), {"score": 7, "issues": []})


if __name__ == "__main__":
    unittest.main()
