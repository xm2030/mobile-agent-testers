"""scripts/ios/type.py: offline tests for option-injection safety and empty input."""
import contextlib
import importlib.util
import io
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "ios" / "type.py"


def _load_ios_type():
    spec = importlib.util.spec_from_file_location("ios_type", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class IosTypeTests(unittest.TestCase):
    def test_fallback_uses_end_of_options_for_leading_dash(self):
        ios_type = _load_ios_type()
        cases = [
            ("-42", "-42"),
            ("--help", "--help"),
            ("-caf\u00e9", "-cafe"),
        ]
        for raw, expected_ascii in cases:
            with self.subTest(text=raw):
                calls = []

                def fake_run(cmd, **kwargs):
                    calls.append((cmd, kwargs))
                    if cmd[:3] == ["xcrun", "simctl", "pbcopy"]:
                        return subprocess.CompletedProcess(cmd, 1, "", "pbcopy failed")
                    return subprocess.CompletedProcess(cmd, 0, "", "")

                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    rc = ios_type.type_text(raw, "SIM-1", run=fake_run)

                self.assertEqual(rc, 0)
                type_calls = [cmd for cmd, _ in calls if cmd[:2] == ["axe", "type"]]
                self.assertEqual(
                    type_calls,
                    [["axe", "type", "--udid", "SIM-1", "--", expected_ascii]],
                )
                self.assertIn("typed:", buf.getvalue())

    def test_empty_input_clears_field_without_paste_or_type(self):
        ios_type = _load_ios_type()
        calls = []

        def fake_run(cmd, **kwargs):
            calls.append((cmd, kwargs))
            return subprocess.CompletedProcess(cmd, 0, "", "")

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ios_type.type_text("", "SIM-1", run=fake_run)

        self.assertEqual(rc, 0)
        cmds = [cmd for cmd, _ in calls]
        self.assertEqual(
            cmds,
            [
                ["axe", "key-combo", "--modifiers", "227", "--key", "4", "--udid", "SIM-1"],
                ["axe", "key", "42", "--udid", "SIM-1"],
                [
                    "axe",
                    "key-sequence",
                    "--keycodes",
                    ",".join(["42"] * 60),
                    "--delay",
                    "0.02",
                    "--udid",
                    "SIM-1",
                ],
            ],
        )
        self.assertFalse(any(cmd[0] == "xcrun" for cmd in cmds))
        self.assertFalse(any(cmd[:2] == ["axe", "type"] for cmd in cmds))
        self.assertFalse(
            any(cmd[:2] == ["axe", "key-combo"] and "25" in cmd for cmd in cmds)
        )
        self.assertIn("typed:", buf.getvalue())

    def test_paste_happy_path_skips_fallback(self):
        ios_type = _load_ios_type()
        calls = []

        def fake_run(cmd, **kwargs):
            calls.append((cmd, kwargs))
            return subprocess.CompletedProcess(cmd, 0, "", "")

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ios_type.type_text("caf\u00e9 -42", "SIM-1", run=fake_run)

        self.assertEqual(rc, 0)
        pbcopy_calls = [
            (cmd, kwargs)
            for cmd, kwargs in calls
            if cmd[:3] == ["xcrun", "simctl", "pbcopy"]
        ]
        self.assertEqual(len(pbcopy_calls), 1)
        self.assertEqual(pbcopy_calls[0][0], ["xcrun", "simctl", "pbcopy", "SIM-1"])
        self.assertEqual(pbcopy_calls[0][1].get("input"), "caf\u00e9 -42")
        self.assertTrue(
            any(cmd == ["axe", "key-combo", "--modifiers", "227", "--key", "25", "--udid", "SIM-1"] for cmd, _ in calls)
        )
        self.assertFalse(any(cmd[:2] == ["axe", "type"] for cmd, _ in calls))
        self.assertIn("typed:", buf.getvalue())

    def test_fallback_failure_returns_nonzero_and_prints_error(self):
        ios_type = _load_ios_type()

        def fake_run(cmd, **kwargs):
            if cmd[:3] == ["xcrun", "simctl", "pbcopy"]:
                return subprocess.CompletedProcess(cmd, 1, "", "pbcopy failed")
            if cmd[:2] == ["axe", "type"]:
                return subprocess.CompletedProcess(cmd, 2, "", "axe type failed")
            return subprocess.CompletedProcess(cmd, 0, "", "")

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = ios_type.type_text("-42", "SIM-1", run=fake_run)

        self.assertEqual(rc, 2)
        self.assertEqual(buf.getvalue().strip(), "failed: axe type failed")


if __name__ == "__main__":
    unittest.main()
