"""scripts/reliability.py: log parsing, and docs/reliability.md matches its data."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import reliability  # noqa: E402

AGENT_LOG = """2026-12-18T19:40:01.1234567Z ravi: finished (17 turns, $0.09)
2026-12-18T19:40:02.1234567Z replay: stopped at step 7 of 13 (target_not_found, tapOn by name, after tapOn by name, eraseText, inputText), after 52 s
2026-12-18T19:40:03.1234567Z Agent finished (exit 0), 23 files
"""
SERIES_LOG = (
    "replays: ravi-20261125T212224: 17 of 20 replays give what the trace recorded (17 pass, 3 FAIL), "
    "1 with the network of the tools closed (pass), median 67 s, 16 steps; stops: oracle_failed at step s15\n"
    "replays: tiny-todo-one-tasks: 10 of 10 replays give what the trace recorded (10 bug), "
    "1 with the network of the tools closed (bug), median 62 s, 11 steps\n"
)


class ParseTest(unittest.TestCase):
    def test_agent_job(self):
        got = reliability.parse_log(AGENT_LOG)
        self.assertTrue(got["agent"])
        self.assertEqual((got["persona"], got["turns"], got["price_usd"]), ("ravi", 17, 0.09))
        self.assertEqual(got["first_replay"], {"outcome": "stopped", "step": 7, "of": 13, "stop": "target_not_found"})

    def test_first_replay_pass(self):
        got = reliability.parse_log("replay: pass, 12 steps with no model in 42 s\n")
        self.assertEqual(got["first_replay"]["outcome"], "pass")
        self.assertFalse(got["agent"])

    def test_series(self):
        got = reliability.parse_log(SERIES_LOG)["series"]
        self.assertEqual(got[0], {"trace": "ravi-20261125T212224", "given": 17, "of": 20, "fail": 3, "stops": ["oracle_failed"]})
        # a known bug still there counts as giving what the trace recorded, not as a false alarm
        self.assertEqual((got[1]["given"], got[1]["fail"], got[1]["stops"]), (10, 0, []))

    def test_keeps_no_report_text(self):
        got = reliability.parse_log("Found: the password field shows secret-text\n" + AGENT_LOG)
        self.assertNotIn("secret-text", repr(got))


class DocTest(unittest.TestCase):
    def test_doc_matches_data(self):
        self.assertEqual(reliability.main(["render", "--check"]), 0)

    def test_every_group_run_is_in_the_data(self):
        data = reliability.load()
        for kind, groups in data["groups"].items():
            for g in groups:
                for rid in g["runs"]:
                    with self.subTest(kind=kind, run=rid):
                        self.assertIn(str(rid), data["runs"])


if __name__ == "__main__":
    unittest.main()
