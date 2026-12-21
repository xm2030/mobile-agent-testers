"""scripts/goal_check.py, offline."""
import contextlib
import io
import json
import stat
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goal_check  # noqa: E402

APP = "org.example.app"
TRACE = {"id": "anna-20261125T120000", "steps": [
    {"id": "s1", "action": {"kind": "launchApp", "appId": APP, "clearState": True},
     "checkpoints": [{"id": "a", "check": {"kind": "visible", "target": {"text": "Home"}}}]},
    {"id": "s2", "action": {"kind": "tapOn", "target": {"text": "Settings Tab 3 of 3"}},
     "checkpoints": [{"id": "b", "check": {"kind": "visible", "target": {"text": "Settings"}}},
                     {"id": "c", "check": {"kind": "visible", "target": {"text": "Dark  mode"}}}]},
    {"id": "s3", "action": {"kind": "swipe", "direction": "UP"}, "checkpoints": []}]}


def tree(*texts):
    nodes = "".join(f'<node text="{t}" content-desc="" bounds="[0,0][1,1]"/>' for t in texts)
    return f"<?xml version='1.0' encoding='UTF-8'?><hierarchy rotation=\"0\">{nodes}<node text=\"\" content-desc=\"Send&#10;Tab 2 of 3\"/></hierarchy>"


class GoalCheck(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        (self.dir / "traces" / "app" / "anna").mkdir(parents=True)
        (self.dir / "traces" / "app" / "anna" / "t.trace.json").write_text(json.dumps(TRACE))
        self.results = self.dir / "results" / "anna"
        self.results.mkdir(parents=True)

    def run_it(self, app=APP, persona="anna"):
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            goal_check.main([str(self.results), "--persona", persona, "--app-id", app, "--traces", str(self.dir / "traces")])
        return printed.getvalue()

    def test_reached_when_one_screen_shows_every_text_of_the_last_checked_step(self):
        (self.results / "01.xml").write_text(tree("Home"))
        (self.results / "02.xml").write_text(tree("Settings"))
        (self.results / "03.xml").write_text(tree("Settings", "Dark mode", "Language"))
        self.assertEqual(self.run_it(), "goal: anna-20261125T120000: screen of step s2 (2 texts), reached (first on screen 3 of 3)\n")

    def test_not_reached_when_the_texts_are_on_different_screens(self):
        (self.results / "01.xml").write_text(tree("Settings"))
        (self.results / "02.xml").write_text(tree("Dark mode"))
        printed = self.run_it()
        self.assertIn("not reached on 2 screens", printed)
        self.assertNotIn("Settings\n", printed.split(":", 2)[2])   # no text of the app

    def test_traces_of_another_app_are_left_out(self):
        (self.results / "01.xml").write_text(tree("Settings", "Dark mode"))
        self.assertEqual(self.run_it(app="com.other"), "")

    def test_spaces_and_line_breaks_count_as_one_space(self):
        self.assertIn("Send Tab 2 of 3", goal_check.texts_of(self._write(tree())))

    def test_screen_xml_with_doctype_is_refused(self):
        crafted = '<!DOCTYPE h [<!ENTITY x "EXPANDED">]><hierarchy><node text="&x;" bounds="[0,0][1,1]"/></hierarchy>'
        self.assertEqual(goal_check.texts_of(self._write(crafted)), set())

    def test_persona_dot_and_dotdot_traversal_is_rejected(self):
        (self.dir / "traces" / "escaped.trace.json").write_text(json.dumps(TRACE))
        (self.dir / "traces" / "app" / "sibling.trace.json").write_text(json.dumps(TRACE))
        (self.results / "01.xml").write_text(tree("Settings", "Dark mode"))
        for bad_persona in ("..", ".", "..//"):
            with self.subTest(persona=bad_persona):
                self.assertEqual(self.run_it(persona=bad_persona), "")

    def test_trace_with_null_action_does_not_crash(self):
        bad_trace = {"id": "broken-null-action", "steps": [{"id": "s1", "action": None}]}
        (self.dir / "traces" / "app" / "anna" / "00-bad.trace.json").write_text(json.dumps(bad_trace))
        (self.results / "01.xml").write_text(tree("Settings", "Dark mode"))
        printed = self.run_it()
        self.assertIn("goal: anna-20261125T120000:", printed)
        self.assertIn("reached (first on screen 1 of 1)", printed)

    def test_goal_of_handles_malformed_inputs(self):
        malformed = [
            None,
            {"steps": None},
            {"steps": [{"id": "s1", "checkpoints": None}]},
            {"steps": [{"id": "s1", "checkpoints": [{"check": None}]}]},
            {"steps": [{"id": "s1", "checkpoints": [{"check": {"kind": "visible", "target": None}}]}]},
            {"steps": [{"id": "s1", "checkpoints": [{"check": {"kind": "visible", "target": {"text": None}}}]}]},
        ]
        for trace in malformed:
            with self.subTest(trace=trace):
                self.assertIsNone(goal_check.goal_of(trace))

    def test_symlinked_xml_is_rejected_via_mocked_lstat(self):
        xml_path = self.results / "01.xml"
        xml_path.write_text(tree("Settings", "Dark mode"))
        real_lstat = Path.lstat

        def fake_lstat(path_self):
            if path_self == xml_path:
                return types.SimpleNamespace(st_mode=stat.S_IFLNK | 0o777)
            return real_lstat(path_self)

        with mock.patch.object(Path, "lstat", autospec=True, side_effect=fake_lstat):
            printed = self.run_it()
        self.assertIn("not reached on 0 screens", printed)

    def test_symlinked_trace_is_rejected_via_mocked_lstat(self):
        trace_path = self.dir / "traces" / "app" / "anna" / "t.trace.json"
        (self.results / "01.xml").write_text(tree("Settings", "Dark mode"))
        real_lstat = Path.lstat

        def fake_lstat(path_self):
            if path_self == trace_path:
                return types.SimpleNamespace(st_mode=stat.S_IFLNK | 0o777)
            return real_lstat(path_self)

        with mock.patch.object(Path, "lstat", autospec=True, side_effect=fake_lstat):
            self.assertEqual(self.run_it(), "")

    def test_symlinked_xml_is_rejected_real_symlink(self):
        outside = self.dir / "outside.xml"
        outside.write_text(tree("Settings", "Dark mode"))
        link = self.results / "link.xml"
        try:
            link.symlink_to(outside)
        except OSError:
            self.skipTest("symlinks not permitted in this environment")
        printed = self.run_it()
        self.assertIn("not reached on 0 screens", printed)

    def _write(self, text):
        path = self.results / "x.xml"
        path.write_text(text)
        return path


if __name__ == "__main__":
    unittest.main()
