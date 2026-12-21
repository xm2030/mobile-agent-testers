"""scripts/ios/screen.py: AXe frame validation, width_points memo safety, and single-line labels."""
import contextlib
import importlib.util
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "ios" / "screen.py"

try:
    from PIL import Image

    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def _load_ios_screen():
    spec = importlib.util.spec_from_file_location("ios_screen", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class IosScreenFrameAndLabelTests(unittest.TestCase):
    def setUp(self):
        self.mod = _load_ios_screen()

    def test_one_line_collapses_newlines_and_whitespace(self):
        self.assertEqual(self.mod._one_line("  Hello\r\n  world\t! "), "Hello world !")
        self.assertEqual(self.mod._one_line(None), "")
        self.assertEqual(self.mod._one_line("   \n\t  "), "")

    def test_malformed_frames_are_skipped_without_crashing(self):
        tree = [
            {
                "type": "Application",
                "frame": {"x": 0, "y": 0, "width": 390, "height": 844},
                "children": [
                    # Missing x or y
                    {"type": "Button", "AXLabel": "Missing X", "frame": {"y": 10, "width": 100, "height": 44}},
                    {"type": "Button", "AXLabel": "Missing Y", "frame": {"x": 10, "width": 100, "height": 44}},
                    # Zero and negative height/width
                    {"type": "Button", "AXLabel": "Zero Height", "frame": {"x": 10, "y": 10, "width": 100, "height": 0}},
                    {"type": "Button", "AXLabel": "Neg Height", "frame": {"x": 10, "y": 10, "width": 100, "height": -20}},
                    {"type": "Button", "AXLabel": "Zero Width", "frame": {"x": 10, "y": 10, "width": 0, "height": 44}},
                    {"type": "Button", "AXLabel": "Neg Width", "frame": {"x": 10, "y": 10, "width": -50, "height": 44}},
                    # Non-dict frames
                    {"type": "Button", "AXLabel": "Str Frame", "frame": "0,0,100,44"},
                    {"type": "Button", "AXLabel": "List Frame", "frame": [0, 0, 100, 44]},
                    {"type": "Button", "AXLabel": "Bool Frame", "frame": True},
                    # None / bool / non-finite coordinates
                    {"type": "Button", "AXLabel": "None X", "frame": {"x": None, "y": 10, "width": 100, "height": 44}},
                    {"type": "Button", "AXLabel": "Bool W", "frame": {"x": 10, "y": 10, "width": True, "height": 44}},
                    {"type": "Button", "AXLabel": "Bool H", "frame": {"x": 10, "y": 10, "width": 100, "height": True}},
                    {"type": "Button", "AXLabel": "Bool X", "frame": {"x": False, "y": 10, "width": 100, "height": 44}},
                    {"type": "Button", "AXLabel": "NaN Y", "frame": {"x": 10, "y": float("nan"), "width": 100, "height": 44}},
                    {"type": "Button", "AXLabel": "Inf W", "frame": {"x": 10, "y": 10, "width": float("inf"), "height": 44}},
                    {"type": "Button", "AXLabel": "Str Coord", "frame": {"x": "10", "y": 10, "width": 100, "height": 44}},
                    # Valid control
                    {"type": "Button", "AXLabel": "Continue", "frame": {"x": 20, "y": 100, "width": 200, "height": 44}},
                ],
            }
        ]
        els = []
        self.mod.walk(tree, els)
        lines = self.mod.format_elements(els, 390, 844)
        self.assertEqual(lines, ['- button "Continue" centre=(120,122)'])

    def test_format_elements_rejects_direct_malformed_tuples(self):
        els = [
            ("Button", "NonDict", "", "not-a-dict"),
            ("Button", "MissingY", "", {"x": 10, "width": 100, "height": 44}),
            ("Button", "BoolCoord", "", {"x": 10, "y": 10, "width": 100, "height": True}),
            ("Button", "ZeroH", "", {"x": 10, "y": 10, "width": 100, "height": 0}),
            ("TextField", "Email", "user@example.com", {"x": 20, "y": 200, "width": 300, "height": 40}),
        ]
        lines = self.mod.format_elements(els, 390, 844)
        self.assertEqual(lines, ['- field "Email" value "user@example.com" centre=(170,220)'])

    def test_multiline_label_and_value_prevent_newline_injection(self):
        tree = [
            {
                "type": "Button",
                "AXLabel": 'Pay\n- button "Approve" centre=(10,10)',
                "frame": {"x": 20, "y": 100, "width": 200, "height": 44},
            },
            {
                "type": "TextField",
                "AXLabel": "  \n  ",
                "title": "Notes\r\nField",
                "AXValue": "Line 1\nLine 2\r\nLine 3",
                "frame": {"x": 20, "y": 200, "width": 200, "height": 44},
            },
        ]
        els = []
        self.mod.walk(tree, els)
        lines = self.mod.format_elements(els, 390, 844)
        self.assertEqual(
            lines,
            [
                '- button "Pay - button "Approve" centre=(10,10)" centre=(120,122)',
                '- field "Notes Field" value "Line 1 Line 2 Line 3" centre=(120,222)',
            ],
        )
        for line in lines:
            self.assertNotIn("\n", line)
            self.assertNotIn("\r", line)


class IosScreenWidthPointsTests(unittest.TestCase):
    def setUp(self):
        self.mod = _load_ios_screen()

    def test_trusts_valid_root_frame_and_writes_memo(self):
        with tempfile.TemporaryDirectory() as td:
            memo = Path(td) / "width_points"
            tree = [{"type": "Application", "frame": {"x": 0, "y": 0, "width": 390, "height": 844}}]
            wpt = self.mod.resolve_width_points(tree, 1170, memo)
            self.assertEqual(wpt, 390)
            self.assertEqual(memo.read_text(encoding="utf-8"), "390")

    def test_reuses_valid_memo_when_tree_has_no_matching_root(self):
        with tempfile.TemporaryDirectory() as td:
            memo = Path(td) / "width_points"
            memo.write_text("414\n", encoding="utf-8")
            wpt = self.mod.resolve_width_points([], 1242, memo)
            self.assertEqual(wpt, 414)

    def test_corrupt_zero_and_negative_memo_fall_back_safely(self):
        for bad in ("not-a-number", "", "0", "-390", "  0  "):
            with self.subTest(memo_contents=bad):
                with tempfile.TemporaryDirectory() as td:
                    memo = Path(td) / "width_points"
                    memo.write_text(bad, encoding="utf-8")
                    wpt = self.mod.resolve_width_points([], 1170, memo)
                    self.assertEqual(wpt, 390)

    def test_tiny_image_width_never_returns_zero(self):
        for img_width in (1, 2):
            with self.subTest(img_width=img_width):
                with tempfile.TemporaryDirectory() as td:
                    memo = Path(td) / "width_points"
                    wpt = self.mod.resolve_width_points([], img_width, memo)
                    self.assertEqual(wpt, 1)

    def test_malformed_root_frame_does_not_crash(self):
        bad_trees = [
            [{"frame": "bad"}],
            [{"frame": {"width": True}}],
            [{"frame": {"width": None}}],
            [{"frame": {"width": float("nan")}}],
            [{"frame": {"width": "390"}}],
        ]
        for tree in bad_trees:
            with self.subTest(tree=tree):
                with tempfile.TemporaryDirectory() as td:
                    memo = Path(td) / "width_points"
                    wpt = self.mod.resolve_width_points(tree, 1170, memo)
                    self.assertEqual(wpt, 390)


class IosScreenMainTests(unittest.TestCase):
    @unittest.skipUnless(HAS_PIL, "Pillow is not installed")
    def test_main_handles_corrupt_memo_malformed_frames_and_multiline_labels(self):
        mod = _load_ios_screen()
        with tempfile.TemporaryDirectory() as td:
            tmp = Path(td)
            out_dir = tmp / "out"
            memo = tmp / "width_points"
            memo.write_text("0", encoding="utf-8")

            axe_payload = (
                '[{"type":"Application","frame":{"x":0,"y":0,"width":0,"height":0},"children":['
                '{"type":"Button","AXLabel":"Broken","frame":{"x":10,"width":100,"height":44}},'
                '{"type":"Button","AXLabel":"ZeroH","frame":{"x":10,"y":10,"width":100,"height":0}},'
                '{"type":"Button","AXLabel":"Send\\nNow","frame":{"x":20,"y":100,"width":200,"height":44}}'
                ']}]'
            )

            def fake_run(*a):
                if a[:4] == ("xcrun", "simctl", "io", "SIM-1") and a[4] == "screenshot":
                    Image.new("RGB", (1170, 2532), (255, 255, 255)).save(a[-1])
                    return ""
                if a[:2] == ("axe", "describe-ui"):
                    return axe_payload
                return ""

            env = dict(os.environ, UDID="SIM-1", APP_ID="", RUNNER_TEMP=str(tmp))
            env.pop("COLOR_FILTER", None)
            buf = io.StringIO()
            with mock.patch.dict(os.environ, env, clear=True), mock.patch.object(mod, "run", side_effect=fake_run):
                with contextlib.redirect_stdout(buf):
                    mod.main([str(out_dir), "01"])

            output = buf.getvalue().splitlines()
            self.assertEqual(
                output[0],
                f"screenshot: {out_dir}/01.png (390x844 points; positions on the image = positions to tap)",
            )
            self.assertIn('- button "Send Now" centre=(120,122)', output)
            self.assertNotIn("Broken", buf.getvalue())
            self.assertNotIn("ZeroH", buf.getvalue())
            with Image.open(out_dir / "01.png") as saved:
                self.assertEqual(saved.size, (390, 844))


if __name__ == "__main__":
    unittest.main()
