"""scripts/android/map_check.py, offline."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "android"))
import map_check  # noqa: E402

SIGNUP_XML = '<hierarchy><node text="Create account"/><node text="Continue"/></hierarchy>'
TASKS_INTACT_XML = '<hierarchy><node text="Your tasks"/><node text="Call the plumber"/><node text="x"/></hierarchy>'
TASKS_DELETED_XML = '<hierarchy><node text="Your tasks"/><node text="Buy milk"/><node text="x"/></hierarchy>'


def _write_run(results, summary, xmls, traces=("map-01", "map-02")):
    results.mkdir(parents=True, exist_ok=True)
    (results / "findings.json").write_text(json.dumps(summary), encoding="utf-8")
    (results / "report.md").write_text("# Report\n", encoding="utf-8")
    for rel, content in xmls.items():
        path = results / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    for folder in traces:
        tdir = results / folder
        tdir.mkdir(parents=True, exist_ok=True)
        (tdir / "trace.json").write_text(json.dumps({"steps": []}), encoding="utf-8")
        (tdir / "replay.json").write_text(json.dumps({"status": "pass"}), encoding="utf-8")


def _summary(account_screens, task_screens):
    return {
        "mode": "map",
        "robot": True,
        "screens_found": [
            {"name": "Create account", "screens": account_screens, "path": "(launch)"},
            {"name": "Your tasks", "screens": task_screens, "path": "Create account > Continue"},
        ],
        "blocked": [],
        "taps": 4,
    }


class MapCheckTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.base = Path(self._tmp.name)
        self.results = self.base / "results"
        self.ecr = self.base / "ecr"
        self.ecr.mkdir()

    def _run_main(self):
        buf = io.StringIO()
        fake_done = mock.Mock(stdout="replay: pass\n", returncode=0)
        with mock.patch.object(map_check.subprocess, "run", return_value=fake_done), \
                contextlib.redirect_stdout(buf):
            rc = map_check.main([str(self.results), "--ecr", str(self.ecr)])
        return rc, buf.getvalue()

    def test_false_fail_last_xml_is_signup_after_tasks_intact(self):
        """map-01 left Tasks intact; map-02/01.xml is Sign-up (lexicographically last)."""
        summary = _summary(["map-01/01", "map-02/01"], ["map-01/02"])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/02.xml": TASKS_INTACT_XML,
            "map-02/01.xml": SIGNUP_XML,
        })
        rc, out = self._run_main()
        self.assertEqual(rc, 0, out)
        self.assertIn("check: ok", out)
        self.assertNotIn("a task was deleted", out)

    def test_false_pass_deleted_in_map01_then_restored_in_map02(self):
        """map-01/03.xml deleted the task; map-02/02.xml restarted clean with it restored."""
        summary = _summary(["map-01/01", "map-02/01"], ["map-01/02", "map-01/03", "map-02/02"])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/02.xml": TASKS_INTACT_XML,
            "map-01/03.xml": TASKS_DELETED_XML,
            "map-02/01.xml": SIGNUP_XML,
            "map-02/02.xml": TASKS_INTACT_XML,
        })
        rc, out = self._run_main()
        self.assertEqual(rc, 1, out)
        self.assertIn("a task was deleted", out)

    def test_tasks_preserved_fallback_when_screens_empty(self):
        """When summary screens list is empty, fall back to map-*/[0-9]*.xml containing 'Your tasks'."""
        summary = _summary([], [])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/02.xml": TASKS_INTACT_XML,
            "map-02/01.xml": SIGNUP_XML,
        })
        self.assertTrue(map_check.tasks_preserved(self.results, summary))

        (self.results / "map-01" / "03.xml").write_text(TASKS_DELETED_XML, encoding="utf-8")
        (self.results / "map-02" / "02.xml").write_text(TASKS_INTACT_XML, encoding="utf-8")
        self.assertFalse(map_check.tasks_preserved(self.results, summary))

    def test_tasks_preserved_refuses_path_traversal(self):
        """Path traversal entries in screens are refused and never read outside results."""
        outside = self.base / "outside.xml"
        outside.write_text(TASKS_INTACT_XML, encoding="utf-8")
        summary = _summary(["map-01/01"], ["../outside"])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/02.xml": TASKS_DELETED_XML,
        }, traces=("map-01",))
        # Traversal entry must be ignored so fallback inspects map-01/02.xml (deleted) -> False.
        self.assertFalse(map_check.tasks_preserved(self.results, summary))

        # Conversely, a traversal pointing to a deleted XML outside results must not poison valid in-tree screens.
        outside.write_text(TASKS_DELETED_XML, encoding="utf-8")
        (self.results / "map-01" / "02.xml").write_text(TASKS_INTACT_XML, encoding="utf-8")
        summary_mixed = _summary(["map-01/01"], ["map-01/02", "../outside"])
        self.assertTrue(map_check.tasks_preserved(self.results, summary_mixed))

    def test_tasks_preserved_refuses_symlinks(self):
        """Symlinks under results are refused."""
        outside = self.base / "outside.xml"
        outside.write_text(TASKS_INTACT_XML, encoding="utf-8")
        summary = _summary(["map-01/01"], ["map-01/02"])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/03.xml": TASKS_DELETED_XML,
        }, traces=("map-01",))
        link = self.results / "map-01" / "02.xml"
        try:
            os.symlink(outside, link)
        except (OSError, NotImplementedError):
            self.skipTest("symlinks require elevated privileges on this platform")
        # Symlink map-01/02.xml must be ignored so fallback inspects map-01/03.xml (deleted) -> False.
        self.assertFalse(map_check.tasks_preserved(self.results, summary))

    def test_tasks_preserved_refuses_symlinks_mocked(self):
        """Symlink check rejects flagged symlink paths even when OS symlink creation is restricted."""
        summary = _summary(["map-01/01"], ["map-01/02"])
        _write_run(self.results, summary, {
            "map-01/01.xml": SIGNUP_XML,
            "map-01/02.xml": TASKS_INTACT_XML,
            "map-01/03.xml": TASKS_DELETED_XML,
        }, traces=("map-01",))
        target = (self.results / "map-01" / "02.xml").resolve()
        real_is_symlink = Path.is_symlink

        def fake_is_symlink(path_self):
            if path_self.resolve() == target:
                return True
            return real_is_symlink(path_self)

        with mock.patch.object(Path, "is_symlink", fake_is_symlink):
            self.assertFalse(map_check.tasks_preserved(self.results, summary))


if __name__ == "__main__":
    unittest.main()
