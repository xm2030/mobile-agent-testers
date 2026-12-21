"""scripts/map_diff.py: what changed since a kept map, found by the robot with no model."""
import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "android"))
sys.path.insert(0, str(ROOT / "tests"))
import crawl  # noqa: E402
import map_diff  # noqa: E402
from test_crawl import APP, FakeShop  # noqa: E402


class NextVersion(FakeShop):
    """The same app, one version later: Settings has a new Language screen, Help lost its Notes,
    the contact form's Send became "Send message"."""
    SCREENS = dict(FakeShop.SCREENS,
                   settings=("Settings", [], ["Help", "Language", "Log out"]),
                   help=("Help", [], ["Contact us"]),
                   contact=("Write to us", ["Message"], ["Send message"]),
                   language=("Language", [], ["English", "Français", "Deutsch"]))

    def tap(self, x, y):
        fields, controls = self.layout()
        hit = next((name for name, (x1, y1, x2, y2) in fields + controls if x1 <= x <= x2 and y1 <= y <= y2), None)
        if hit == "Language":
            self.taps.append(hit)
            self.stack.append("language")
        elif hit in ("English", "Français", "Deutsch"):
            self.taps.append(hit)
        elif hit == "Send message":
            self.taps.append(hit)
            self.said["contact"] = "Something went wrong"
        else:
            super().tap(x, y)


def robot_map(app):
    folder = Path(tempfile.mkdtemp())
    crawler = crawl.Crawler(app, folder, APP)
    crawler.run()
    crawler.report("anna")
    return folder


class MapDiffTest(unittest.TestCase):
    def test_the_same_app_has_no_change(self):
        kept = Path(tempfile.mkdtemp()) / "traces" / "shop" / "map.json"
        map_diff.save(robot_map(FakeShop()), APP, kept)
        saved = json.loads(kept.read_text())
        self.assertEqual(saved["app_id"], APP)
        self.assertEqual(len(saved["screens"]), 7)
        again = robot_map(FakeShop())
        changes = map_diff.compare(saved["screens"], map_diff.robot_screens(again))
        self.assertEqual(changes, {"new": [], "changed": [], "not_reached": [], "same": 7})

    def test_new_changed_and_not_reached_screens_of_the_next_version(self):
        kept = Path(tempfile.mkdtemp()) / "map.json"
        map_diff.save(robot_map(FakeShop()), APP, kept)
        now = robot_map(NextVersion())
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            map_diff.main(["compare", str(kept), str(now)])
        changes = json.loads((now / "changes.json").read_text())
        self.assertEqual([s["name"] for s in changes["new"]], ["Language"])
        self.assertEqual(changes["new"][0]["path"], "Create your account > Your tasks > Settings")
        changed = {s["name"]: s for s in changes["changed"]}
        self.assertEqual(set(changed), {"Settings", "Help", "Write to us"})
        self.assertEqual(changed["Settings"]["added"], ["label:Language"])
        self.assertEqual(changed["Help"]["gone"], ["label:Notes"])
        self.assertEqual(changed["Write to us"]["added"], ["label:Send message"])
        self.assertEqual(changed["Write to us"]["gone"], ["label:Send"])
        self.assertEqual([s["name"] for s in changes["not_reached"]], ["Your notes"])
        self.assertEqual(changes["same"], 3)
        words = (now / "changes.md").read_text()
        self.assertIn('**Settings** (from Create your account > Your tasks): added "Language"', words)
        # the public line counts, it never names a screen
        line = printed.getvalue()
        self.assertEqual(line.strip(), "changes: 1 new screens, 3 changed, 3 unchanged, 1 not reached")
        for name in ("Language", "Settings", "notes"):
            self.assertNotIn(name, line)

    def test_an_unreadable_kept_map_never_fails_the_run(self):
        bad = Path(tempfile.mkdtemp()) / "map.json"
        bad.write_text("not json")
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            self.assertEqual(map_diff.main(["compare", str(bad), str(robot_map(FakeShop()))]), 0)
        self.assertIn("could not be read", printed.getvalue())

    def test_find_the_kept_map_of_this_app_only(self):
        traces = Path(tempfile.mkdtemp())
        (traces / "other").mkdir()
        (traces / "other" / "map.json").write_text(json.dumps({"app_id": "org.other", "screens": []}))
        self.assertIsNone(map_diff.find(APP, traces))
        map_diff.save(robot_map(FakeShop()), APP, traces / "shop" / "map.json")
        self.assertEqual(map_diff.find(APP, traces), traces / "shop" / "map.json")
        self.assertEqual(map_diff.find(APP, traces / "shop"), traces / "shop" / "map.json")   # replay_traces=traces/shop

    def test_the_runner_checks_changes_before_the_replays_and_calls_no_agent(self):
        text = (ROOT / "scripts/android/run_agent.sh").read_text()
        block = text[text.index('if [ "${MAP:-none}" = changes ]'):text.index('if [ -n "${REPLAY_TRACES:-}" ]; then')]
        self.assertIn("map_diff.py compare", block)
        self.assertIn("REPLAY_TIMES=1", block)
        self.assertLess(block.index("export ECR_REAL_ADB"), block.index("crawl.py"))   # the shim needs the real adb
        self.assertNotIn("claude", block)

    def test_robot_screens_blocks_path_traversal_and_absolute_paths(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, True)
        outside = base / "outside"
        outside.mkdir()
        secret_xml = (
            '<hierarchy><node class="android.widget.Button" package="com.secret" '
            'text="Secret Token" content-desc="" resource-id="com.secret:id/leak" '
            'clickable="true" password="false" bounds="[0,0][100,100]"/></hierarchy>'
        )
        (outside / "secret.xml").write_text(secret_xml, encoding="utf-8")

        results = base / "results"
        (results / "map-01").mkdir(parents=True)
        (results / "findings.json").write_text(json.dumps({
            "mode": "map",
            "screens_found": [
                {"name": "Rel", "path": "start", "screens": ["../outside/secret"]},
                {"name": "Nested", "path": "start", "screens": ["map-01/../../outside/secret"]},
                {"name": "Abs", "path": "start", "screens": [str(outside / "secret")]},
            ],
        }), encoding="utf-8")

        screens = map_diff.robot_screens(results)
        for s in screens:
            self.assertEqual(s["signature"], [])
        saved_path = base / "map.json"
        map_diff.save(results, APP, saved_path)
        saved_text = saved_path.read_text(encoding="utf-8")
        self.assertNotIn("Secret Token", saved_text)
        self.assertNotIn("com.secret:id/leak", saved_text)

    def test_robot_screens_skips_symlinked_xml(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, True)
        outside = base / "outside"
        outside.mkdir()
        secret_xml = (
            '<hierarchy><node class="android.widget.Button" package="com.secret" '
            'text="Secret Link" content-desc="" resource-id="com.secret:id/link" '
            'clickable="true" password="false" bounds="[0,0][100,100]"/></hierarchy>'
        )
        target = outside / "secret.xml"
        target.write_text(secret_xml, encoding="utf-8")

        results = base / "results"
        (results / "map-01").mkdir(parents=True)
        link = results / "map-01" / "01.xml"
        try:
            link.symlink_to(target)
        except OSError:
            self.skipTest("symlinks are not permitted in this environment")
        (results / "findings.json").write_text(json.dumps({
            "mode": "map",
            "screens_found": [{"name": "Linked", "path": "start", "screens": ["map-01/01"]}],
        }), encoding="utf-8")

        screens = map_diff.robot_screens(results)
        self.assertEqual(screens, [{"name": "Linked", "path": "start", "signature": []}])

    def test_robot_screens_handles_malformed_findings(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, True)
        results = base / "results"
        results.mkdir()
        payloads = [
            [],
            ["bad"],
            "err",
            {"screens_found": None},
            {"screens_found": "bad"},
            {"screens_found": [
                "bad",
                None,
                {"name": "NullScreens", "path": "start", "screens": None},
                {"name": "BadWhere", "path": "start", "screens": [["01"], 123, None]},
            ]},
        ]
        for payload in payloads:
            (results / "findings.json").write_text(json.dumps(payload), encoding="utf-8")
            screens = map_diff.robot_screens(results)
            self.assertIsInstance(screens, list)
            for s in screens:
                self.assertEqual(s["signature"], [])

    def test_compare_does_not_match_unnamed_screens_by_missing_title(self):
        kept = [
            {"name": None, "path": "a", "signature": ["label:Back", "label:Alpha", "label:Beta", "label:Gamma"]},
            {"name": "", "path": "empty-a", "signature": []},
        ]
        now = [
            {"name": None, "path": "b", "signature": ["label:Back", "label:One", "label:Two", "label:Three"]},
            {"name": "", "path": "empty-b", "signature": []},
        ]
        changes = map_diff.compare(kept, now)
        self.assertEqual(changes["same"], 0)
        self.assertEqual(changes["changed"], [])
        self.assertEqual(len(changes["new"]), 2)
        self.assertEqual(len(changes["not_reached"]), 2)

    def test_compare_handles_malformed_screen_entries(self):
        kept = [
            None,
            "bad",
            {"name": "Settings", "path": "home", "signature": None},
            {"name": "BrokenSig", "path": "home", "signature": [{"nested": 1}, "label:Save", 123]},
            {"name": "Help"},
        ]
        now = [
            None,
            42,
            {"name": "BrokenSig", "path": "home", "signature": ["label:Save"]},
            {"name": "MissingSig", "path": "home"},
        ]
        changes = map_diff.compare(kept, now)
        self.assertEqual(changes["same"], 1)
        self.assertEqual([s["name"] for s in changes["new"]], ["MissingSig"])
        self.assertEqual([s["name"] for s in changes["not_reached"]], ["Settings", "Help"])
        # Rendered markdown should also succeed cleanly.
        rendered = map_diff.words(changes)
        self.assertIn("MissingSig", rendered)
        self.assertIn("Settings", rendered)

    def test_save_and_compare_write_outputs_atomically(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, True)
        results_old = robot_map(FakeShop())
        self.addCleanup(shutil.rmtree, results_old, True)
        results_new = robot_map(NextVersion())
        self.addCleanup(shutil.rmtree, results_new, True)
        kept = base / "traces" / "shop" / "map.json"

        with mock.patch("os.replace", wraps=os.replace) as replace_mock:
            map_diff.save(results_old, APP, kept)
            self.assertEqual(replace_mock.call_count, 1)
            self.assertEqual(Path(replace_mock.call_args[0][1]), kept)

        with mock.patch("os.replace", wraps=os.replace) as replace_mock:
            with contextlib.redirect_stdout(io.StringIO()):
                rc = map_diff.main(["compare", str(kept), str(results_new)])
            self.assertEqual(rc, 0)
            targets = [Path(call.args[1]) for call in replace_mock.call_args_list]
            self.assertEqual(targets, [results_new / "changes.json", results_new / "changes.md"])

        self.assertEqual(json.loads(kept.read_text(encoding="utf-8"))["app_id"], APP)
        self.assertIn("new", json.loads((results_new / "changes.json").read_text(encoding="utf-8")))
        self.assertIn("# What changed since the kept map", (results_new / "changes.md").read_text(encoding="utf-8"))

    def test_save_and_compare_do_not_follow_symlinks(self):
        base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, base, True)
        outside = base / "outside"
        outside.mkdir()
        victim_map = outside / "victim-map.json"
        victim_json = outside / "victim-changes.json"
        victim_md = outside / "victim-changes.md"
        for victim in (victim_map, victim_json, victim_md):
            victim.write_text("KEEP", encoding="utf-8")

        results_old = robot_map(FakeShop())
        self.addCleanup(shutil.rmtree, results_old, True)
        results_new = robot_map(NextVersion())
        self.addCleanup(shutil.rmtree, results_new, True)

        kept = base / "map.json"
        changes_json = results_new / "changes.json"
        changes_md = results_new / "changes.md"
        try:
            kept.symlink_to(victim_map)
            changes_json.symlink_to(victim_json)
            changes_md.symlink_to(victim_md)
        except OSError:
            self.skipTest("symlinks are not permitted in this environment")

        map_diff.save(results_old, APP, kept)
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(map_diff.main(["compare", str(kept), str(results_new)]), 0)

        for victim in (victim_map, victim_json, victim_md):
            self.assertEqual(victim.read_text(encoding="utf-8"), "KEEP")
        for out_path in (kept, changes_json, changes_md):
            self.assertFalse(out_path.is_symlink())

    def test_words_sanitizes_multiline_markdown_and_html_injection(self):
        changes = {
            "new": [{
                "name": "Home\n\n<script>alert(1)</script>\n## Fake",
                "path": "Start > Step\r\n## Injected\n[bad](https://evil.example)",
            }],
            "changed": [{
                "name": "Edit **bold** `code`",
                "path": "Start > <img src=x onerror=alert(1)>",
                "added": [
                    "label:Save\n## Evil <svg/onload=1> *em* `tick` [x](https://evil.example)",
                    "id:com.app:id/btn\n<script>x</script>",
                ],
                "gone": ["raw_ctrl\r\n<b>old</b>"],
            }],
            "not_reached": [{
                "name": "Hidden\n> quote",
                "path": "Start > *secret*",
            }],
            "same": 1,
        }
        rendered = map_diff.words(changes)

        for raw_tag in ("<script>", "<img", "<svg", "<b>"):
            self.assertNotIn(raw_tag, rendered)
        self.assertIn("&lt;script&gt;alert(1)&lt;/script&gt;", rendered)
        self.assertIn("Start > Step", rendered)
        self.assertIn(r"\[bad\](https://evil.example)", rendered)
        self.assertIn(r"\*\*bold\*\*", rendered)
        self.assertIn(r"\`code\`", rendered)
        self.assertIn(r"\*em\*", rendered)
        self.assertIn(r"\*secret\*", rendered)

        headings = [line for line in rendered.splitlines() if line.startswith("#")]
        self.assertEqual(
            headings,
            [
                "# What changed since the kept map",
                "## New screens",
                "## Changed screens",
                "## Not reached this time",
            ],
        )
        blockquotes = [line for line in rendered.splitlines() if line.lstrip().startswith(">")]
        self.assertEqual(blockquotes, [])


if __name__ == "__main__":
    unittest.main()
