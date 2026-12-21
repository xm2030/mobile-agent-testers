"""scripts/map_stats.py: path safety, symlink blocking, and malformed findings handling."""
import contextlib
import io
import json
import shutil
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "android"))
import map_stats  # noqa: E402

SECRET_XML = (
    '<hierarchy><node class="android.widget.Button" package="com.secret" '
    'text="Secret Control" content-desc="" resource-id="com.secret:id/secret" '
    'clickable="true" password="false" bounds="[0,0][100,100]"/></hierarchy>'
)
NORMAL_XML = (
    '<hierarchy><node class="android.widget.Button" package="com.example.shop" '
    'text="Continue" content-desc="" resource-id="com.example.shop:id/go" '
    'clickable="true" password="false" bounds="[0,0][100,100]"/></hierarchy>'
)


class MapStatsSecurityTest(unittest.TestCase):
    def setUp(self):
        self.base = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.base, True)
        self.outside = self.base / "outside"
        self.outside.mkdir()
        self.secret_file = self.outside / "secret.xml"
        self.secret_file.write_text(SECRET_XML, encoding="utf-8")
        self.results = self.base / "results"
        (self.results / "map-01").mkdir(parents=True)
        (self.results / "map-01" / "01.xml").write_text(NORMAL_XML, encoding="utf-8")

    def test_screen_xml_allows_regular_file_and_blocks_traversal_and_absolute(self):
        good = map_stats.screen_xml(self.results, "map-01/01")
        self.assertIsNotNone(good)
        self.assertIn("id:com.example.shop:id/go", map_stats.sig(good))

        for bad in (
            "../outside/secret",
            "map-01/../../outside/secret",
            str(self.outside / "secret"),
            "",
            None,
            ["map-01/01"],
            123,
        ):
            self.assertIsNone(map_stats.screen_xml(self.results, bad), f"expected None for {bad!r}")

    def test_sig_and_screen_xml_reject_symlink_mode(self):
        target = self.results / "map-01" / "01.xml"
        symlink_stat = SimpleNamespace(st_mode=stat.S_IFLNK | 0o777)
        with mock.patch.object(Path, "lstat", return_value=symlink_stat):
            self.assertIsNone(map_stats.screen_xml(self.results, "map-01/01"))
            self.assertEqual(map_stats.sig(target), set())

    def test_real_symlinks_rejected_in_sig_screen_xml_and_signatures(self):
        link_file = self.results / "map-01" / "02.xml"
        agent_dir = self.results / "agent"
        agent_dir.mkdir()
        agent_link = agent_dir / "01.xml"
        linked_subdir = self.results / "map-link"
        try:
            link_file.symlink_to(self.secret_file)
            agent_link.symlink_to(self.secret_file)
            linked_subdir.symlink_to(self.outside, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks are not permitted in this environment")

        self.assertIsNone(map_stats.screen_xml(self.results, "map-01/02"))
        self.assertIsNone(map_stats.screen_xml(self.results, "map-link/secret"))
        self.assertEqual(map_stats.sig(link_file), set())
        self.assertEqual(map_stats.signatures(agent_dir), {"01": set()})

    def test_stats_blocks_path_traversal_from_robot_findings(self):
        (self.results / "findings.json").write_text(json.dumps({
            "mode": "map",
            "screens_found": [
                {"name": "Traversal", "screens": ["../outside/secret", str(self.outside / "secret")]},
            ],
            "blocked": [],
        }), encoding="utf-8")
        agent_dir = self.results / "agent"
        agent_dir.mkdir()
        (agent_dir / "01.xml").write_text(SECRET_XML, encoding="utf-8")
        (agent_dir / "findings.json").write_text(json.dumps({
            "mode": "map",
            "screens_found": [{"name": "Agent Screen", "screens": ["01"]}],
        }), encoding="utf-8")

        result = map_stats.stats(self.results)
        # If robot had read ../outside/secret.xml, it would have matched Agent Screen as already known.
        self.assertEqual(
            [s["name"] for s in result["screens"] if s["found_by"] == "agent"],
            ["Agent Screen"],
        )

    def test_stats_handles_malformed_findings(self):
        agent_dir = self.results / "agent"
        agent_dir.mkdir()
        (agent_dir / "01.xml").write_text(NORMAL_XML, encoding="utf-8")

        robot_payloads = [
            [],
            ["bad"],
            "err",
            {"screens_found": None, "blocked": None},
            {"screens_found": "bad", "blocked": "bad"},
            {
                "screens_found": [
                    "bad",
                    None,
                    {"name": "NullScreens", "screens": None},
                    {"name": "Unhashable", "screens": [["01"], 123, None]},
                ],
                "blocked": ["bad", None, {"name": "Sign-up"}],
            },
        ]
        agent_payloads = [
            [],
            "err",
            {"screens_found": None},
            {"screens_found": ["bad", None]},
            {"screens_found": [{"name": "NullScreens", "screens": None}]},
            {"screens_found": [{"name": "Unhashable", "screens": [["01"], {"x": 1}, None]}]},
        ]
        for robot_payload in robot_payloads:
            (self.results / "findings.json").write_text(json.dumps(robot_payload), encoding="utf-8")
            for agent_payload in agent_payloads:
                (agent_dir / "findings.json").write_text(json.dumps(agent_payload), encoding="utf-8")
                res = map_stats.stats(self.results)
                self.assertIsInstance(res, dict)
                self.assertIsInstance(res["screens"], list)
                self.assertIsInstance(res["blocked"], list)

    def test_main_ignores_boolean_and_non_finite_costs(self):
        (self.results / "findings.json").write_text(json.dumps({"screens_found": [], "blocked": []}), encoding="utf-8")
        agent_dir = self.results / "agent"
        agent_dir.mkdir()
        (agent_dir / "findings.json").write_text(json.dumps({"screens_found": []}), encoding="utf-8")
        for bad_cost in (True, False, float("nan"), float("inf")):
            agent_out = self.base / "agent-output.json"
            haiku_out = self.base / "haiku-output.json"
            agent_out.write_text(json.dumps({"num_turns": 3, "total_cost_usd": bad_cost}), encoding="utf-8")
            haiku_out.write_text(json.dumps({"num_turns": 2, "total_cost_usd": bad_cost}), encoding="utf-8")
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                rc = map_stats.main([str(self.results), "--agent-output", str(agent_out), "--haiku-output", str(haiku_out)])
            self.assertEqual(rc, 0)
            self.assertNotIn("$", printed.getvalue(), f"unexpected cost formatted for {bad_cost!r}: {printed.getvalue()!r}")

    def test_main_writes_map_stats_atomically_without_following_symlink(self):
        (self.results / "findings.json").write_text(json.dumps({"screens_found": [], "blocked": []}), encoding="utf-8")
        out_path = self.results / "map-stats.json"
        with mock.patch("map_stats.os.replace", wraps=map_stats.os.replace) as replace_mock:
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                rc = map_stats.main([str(self.results)])
            self.assertEqual(rc, 0)
            self.assertTrue(replace_mock.called, "map-stats.json should be written atomically via os.replace")
        saved = json.loads(out_path.read_text(encoding="utf-8"))
        self.assertIn("screens", saved)

        # Also verify with a real symlink when the platform permits creating one.
        victim = self.outside / "victim.json"
        victim.write_text("KEEP", encoding="utf-8")
        out_path.unlink()
        try:
            out_path.symlink_to(victim)
        except OSError:
            return
        with contextlib.redirect_stdout(io.StringIO()):
            map_stats.main([str(self.results)])
        self.assertEqual(victim.read_text(encoding="utf-8"), "KEEP")
        self.assertFalse(out_path.is_symlink())


if __name__ == "__main__":
    unittest.main()
