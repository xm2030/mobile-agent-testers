"""scripts/repair.py through scripts/replay_set.py --repair, offline: stand-ins for the agent, Explore-Compile-Replay and the phone."""
import contextlib
import io
import json
import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "tests"))
import repair  # noqa: E402
import test_replay_set as base  # noqa: E402


class Tools(base.Tools):
    """Replays of the original trace fail at s3; a repaired one passes. The agent answers from a list."""

    def __init__(self, answers, refusals=(), **more):
        super().__init__(outcomes={"open": "fail", "cut": "fail"}, **more)   # stops at s3
        self.answers, self.refusals, self.prompts = list(answers), list(refusals), []

    def __call__(self, args, cwd, env, timeout):
        if args[0] == "claude":
            self.calls.append(args)
            self.envs.append(env)
            self.prompts.append(args[2])
            answer = self.answers.pop(0)
            return 0, json.dumps({"result": answer, "total_cost_usd": 0.0123, "num_turns": 2, "duration_ms": 9000,
                                  "usage": {"input_tokens": 10, "output_tokens": 50}, "modelUsage": {"claude-sonnet-5-5": {}}})
        if args[0] == "python3" and args[1].endswith("screen.py"):
            self.calls.append(args)
            self.envs.append(env)
            return 0, '- button "Send ›\nTab 2 of 3" centre=(270,2300)\n'
        if "repair" in args:
            self.calls.append(args)
            self.envs.append(env)
            if self.refusals:
                reason = self.refusals.pop(0)
                return 1, f"REFUSED  t  step s3 ({reason})\n      no\n"
            path = Path(args[args.index("repair") + 1])
            trace = json.loads(path.read_text())
            action = json.loads(args[args.index("--action") + 1])
            for step in trace["steps"]:
                if step["id"] == args[args.index("--step") + 1]:
                    step["action"] = action
            path.write_text(json.dumps(trace))
            return 0, "repaired  t  step s3 (maestro)\n"
        if "replay" in args and "attempt-" in " ".join(args):
            self.calls.append(args)
            self.envs.append(env)
            report = Path(args[args.index("--report") + 1])
            report.write_text(json.dumps({"traces": [{"recorded": "pass", "replays": [{"outcome": "pass", "durationMs": 1, "divergences": []}]}]}))
            return 0, "pass\n"
        return super().__call__(args, cwd, env, timeout)


GOOD = '{"stepId": "s3", "action": {"kind": "tapOn", "target": {"text": "Send ›\\nTab 2 of 3"}}, "why": "renamed"}'


class Repair(unittest.TestCase):
    setUp = base.ReplaySet.setUp

    def run_repair(self, tools, *more):
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            code = base.replay_set.main([str(self.folder), "--persona", "anna", "--ecr", str(self.dir), "--out", str(self.out),
                                         "--times", "3", "--repair", "3", *more], run=tools)
        self.assertEqual(code, 0)
        return printed.getvalue(), json.loads((self.out / "replays.json").read_text())

    def test_an_accepted_proposal_is_replayed_three_times_and_keeps_the_checks(self):
        tools = Tools([GOOD])
        printed, kept = self.run_repair(tools)
        attempt = kept["repairs"][0]["attempts"][0]
        self.assertEqual(attempt["result"], "accepted")
        self.assertEqual(attempt["stop"], {"type": "target_not_found", "stepId": "s3"})
        self.assertEqual(attempt["action"], "tapOn by name")
        self.assertEqual(attempt["replaysAfter"], ["pass"] * 3)
        self.assertTrue(attempt["oraclesKept"])
        self.assertEqual(attempt["cost"]["price_usd"], 0.0123)
        self.assertIn("repairs: anna-20261125T120000 attempt 1: stop target_not_found at step s3; proposed step s3, tapOn by name: accepted, "
                      "then 3 of 3 replays pass, checks unchanged; agent $0.0123, 2 turns, 50 tokens out", printed)
        self.assertNotIn("Tab 2 of 3", printed)   # texts of the app stay private by default
        self.assertNotIn("Tab 2 of 3", json.dumps(kept))
        private = json.loads((self.out / "repairs-private.json").read_text())
        self.assertEqual(private[0]["attempts"][0]["proposal"]["action"]["target"]["text"], "Send ›\nTab 2 of 3")

    def test_refusals_go_into_the_next_prompt_and_stop_after_three(self):
        tools = Tools([GOOD, GOOD, '{"stepId": "s3", "action": null, "why": "a new step is needed"}'], refusals=["still_diverges", "not_local"])
        printed, kept = self.run_repair(tools)
        results = [a["result"] for a in kept["repairs"][0]["attempts"]]
        self.assertEqual(results, ["refused: still_diverges", "refused: not_local", "no_proposal"])
        self.assertIn("refused, still_diverges", tools.prompts[1])
        self.assertIn("refused, not_local", tools.prompts[2])
        self.assertNotIn("Earlier proposals", tools.prompts[0])

    def test_the_agent_never_sees_checks_typed_texts_or_the_secret_of_typed_texts(self):
        trace = dict(base.TRACE)
        trace["steps"] = [dict(step) for step in base.TRACE["steps"]]
        trace["steps"][1]["checkpoints"] = [{"id": "ai-s2-send", "check": {"kind": "visible", "target": {"text": "Nearby devices"}}}]
        (self.folder / "anna" / "first.trace.json").write_text(json.dumps(trace), encoding="utf-8")
        tools = Tools([GOOD])
        os.environ.update(CLAUDE_CODE_OAUTH_TOKEN="tok", REPLAY_PARAMS=json.dumps({base.TRACE["id"]: {"TEXT_1": "secret text"}}))
        try:
            printed, _ = self.run_repair(tools)
        finally:
            del os.environ["CLAUDE_CODE_OAUTH_TOKEN"], os.environ["REPLAY_PARAMS"]
        prompt = tools.prompts[0]
        self.assertNotIn("Nearby devices", prompt)
        self.assertNotIn("ai-s2-send", prompt)
        self.assertNotIn(base.TYPED, prompt)
        self.assertNotIn("secret text", prompt)
        self.assertIn('"param": "TEXT_1"', prompt)
        agent_env = [env for args, env in zip(tools.calls, tools.envs) if args[0] == "claude"][0]
        self.assertEqual(agent_env["CLAUDE_CODE_OAUTH_TOKEN"], "tok")
        self.assertNotIn("REPLAY_PARAMS", agent_env)
        repair_env = [env for args, env in zip(tools.calls, tools.envs) if "repair" in args][0]
        self.assertNotIn("CLAUDE_CODE_OAUTH_TOKEN", repair_env)
        self.assertNotIn("secret text", printed)

    def test_public_proposals_show_the_action_but_never_a_typed_text(self):
        tools = Tools(['{"stepId": "s3", "action": {"kind": "inputText", "text": "typed by the agent"}}', GOOD], refusals=["still_diverges"])
        os.environ["PUBLIC_PROPOSALS"] = "true"
        try:
            printed, kept = self.run_repair(tools)
        finally:
            del os.environ["PUBLIC_PROPOSALS"]
        self.assertNotIn("typed by the agent", printed)
        self.assertIn("(typed text left out)", printed)
        self.assertIn('"target":{"text":"Send ›\\nTab 2 of 3"}', printed)
        self.assertEqual(kept["repairs"][0]["attempts"][1]["proposal"]["stepId"], "s3")

    def test_the_agent_read_tool_is_scoped_to_the_attempt_screenshot(self):
        tools = Tools([GOOD])
        self.run_repair(tools)
        claude_args = [args for args in tools.calls if args[0] == "claude"][0]
        allowed = claude_args[claude_args.index("--allowedTools") + 1]
        screenshot = self.out / "repairs" / base.TRACE["id"] / "attempt-1" / "screen.png"
        self.assertEqual(claude_args[claude_args.index("--tools") + 1], "Read")
        self.assertNotEqual(allowed, "Read")
        self.assertEqual(allowed, repair.read_rule(screenshot))

    def test_no_repair_when_every_replay_gives_what_was_recorded(self):
        tools = base.Tools()
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            base.replay_set.main([str(self.folder), "--persona", "anna", "--ecr", str(self.dir), "--out", str(self.out), "--times", "2", "--repair", "3"], run=tools)
        self.assertNotIn("repairs:", printed.getvalue())
        self.assertFalse(any(args[0] == "claude" for args in tools.calls))


class Helpers(unittest.TestCase):
    def test_the_hash_of_the_checks_changes_only_with_the_checks(self):
        trace = json.loads(json.dumps(base.TRACE))
        before = repair.oracles_sha256(trace)
        trace["steps"][1]["action"] = {"kind": "tapOn", "target": {"text": "Other"}}
        self.assertEqual(repair.oracles_sha256(trace), before)
        trace["steps"][1]["checkpoints"] = [{"id": "x", "check": {"kind": "visible", "target": {"text": "A"}}}]
        self.assertNotEqual(repair.oracles_sha256(trace), before)

    def test_the_last_json_object_of_an_answer_is_the_proposal(self):
        self.assertEqual(repair.last_json_object('Here: {"a": 1} then {"stepId": "s3", "action": {"kind": "hideKeyboard"}}'),
                         {"stepId": "s3", "action": {"kind": "hideKeyboard"}})
        self.assertIsNone(repair.last_json_object("no json here"))

    def test_read_rule_scopes_paths_inside_and_outside_repo(self):
        rel = Path("results/anna/repairs/t/attempt-1/screen.png")
        self.assertEqual(repair.read_rule(rel), "Read(results/anna/repairs/t/attempt-1/screen.png)")
        self.assertEqual(repair.read_rule(repair.ROOT / rel), "Read(results/anna/repairs/t/attempt-1/screen.png)")
        self.assertEqual(repair.read_rule(Path("/var/tmp/out/repairs/t/attempt-1/screen.png")),
                         "Read(//var/tmp/out/repairs/t/attempt-1/screen.png)")
        escaped = repair.read_rule(Path("../outside/screen.png"))
        self.assertTrue(escaped.startswith("Read(//") and escaped.endswith("/outside/screen.png)"), escaped)
        self.assertNotIn("..", escaped)

    def test_ask_agent_handles_non_json_output_ending_in_digit(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            proposal, cost = repair.ask_agent("prompt", {}, lambda *a: (1, "claude failed exit 1"), folder)
            self.assertIsNone(proposal)
            self.assertEqual(cost, {"error": "the agent printed no result (exit 1)"})

    def test_ask_agent_parses_claude_event_list(self):
        events = [
            {"type": "system", "subtype": "init"},
            {"type": "result", "result": GOOD, "total_cost_usd": 0.0456, "num_turns": 3, "duration_ms": 1200,
             "usage": {"input_tokens": 11, "output_tokens": 22}, "modelUsage": {"claude-sonnet-5-5": {}}},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            proposal, cost = repair.ask_agent("prompt", {}, lambda *a: (0, json.dumps(events)), folder)
            self.assertEqual(proposal, json.loads(GOOD))
            self.assertEqual(cost["price_usd"], 0.0456)
            self.assertEqual(cost["turns"], 3)
            self.assertEqual(cost["tokens_out"], 22)

    def test_repair_trace_guards_against_dot_and_dotdot_trace_ids(self):
        for bad_id in ("..", "."):
            with self.subTest(bad_id=bad_id), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                trace = dict(base.TRACE, id=bad_id)
                trace_path = root / "first.trace.json"
                trace_path.write_text(json.dumps(trace), encoding="utf-8")
                out = root / "out"

                def fake_run(args, cwd, env, timeout):
                    if args[0] == "claude":
                        return 0, json.dumps({"result": ""})
                    return 0, ""

                repair.repair_trace(
                    trace_path, root, {}, {}, out, 1, fake_run,
                    lambda p: ("fail", [{"type": "target_not_found", "stepId": "s3"}]),
                    lambda: None,
                )
                self.assertFalse((out / "attempt-1").exists())
                self.assertFalse((out / "repairs" / "attempt-1").exists())
                self.assertTrue((out / "repairs" / "first.trace" / "attempt-1").is_dir())

    def test_repair_trace_copies_trace_params_json_for_trace_json(self):
        for trace_name, params_name in (("trace.json", "trace.params.json"), ("first.trace.json", "first.params.json")):
            with self.subTest(trace_name=trace_name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                trace_path = root / trace_name
                trace_path.write_text(json.dumps(base.TRACE), encoding="utf-8")
                params_body = json.dumps({"TEXT_1": "typed secret"})
                (root / params_name).write_text(params_body, encoding="utf-8")
                out = root / "out"
                copied_during_repair = []

                def fake_run(args, cwd, env, timeout):
                    if args[0] == "claude":
                        return 0, json.dumps({"result": GOOD})
                    if "repair" in args:
                        cand = Path(args[args.index("repair") + 1])
                        copied_during_repair.append((cand.parent / params_name).exists())
                        return 1, "REFUSED  t  step s3 (still_diverges)\n"
                    return 0, ""

                repair.repair_trace(
                    trace_path, root, {}, {}, out, 1, fake_run,
                    lambda p: ("fail", [{"type": "target_not_found", "stepId": "s3"}]),
                    lambda: None,
                )
                self.assertEqual(copied_during_repair, [True])
                copied = out / "repairs" / base.TRACE["id"] / "attempt-1" / params_name
                self.assertTrue(copied.is_file())
                self.assertEqual(copied.read_text(encoding="utf-8"), params_body)

    def test_repair_trace_refuses_symlinked_params_mocked_lstat(self):
        for trace_name, params_name in (("trace.json", "trace.params.json"), ("first.trace.json", "first.params.json")):
            with self.subTest(trace_name=trace_name), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                trace_path = root / trace_name
                trace_path.write_text(json.dumps(base.TRACE), encoding="utf-8")
                params_path = root / params_name
                params_path.write_text(json.dumps({"TEXT_1": "secret"}), encoding="utf-8")
                out = root / "out"
                orig_lstat = Path.lstat

                def fake_lstat(self_path, *args, **kwargs):
                    if self_path == params_path:
                        return mock.Mock(st_mode=stat.S_IFLNK | 0o777)
                    return orig_lstat(self_path, *args, **kwargs)

                def fake_run(args, cwd, env, timeout):
                    if args[0] == "claude":
                        return 0, json.dumps({"result": GOOD})
                    if "repair" in args:
                        return 1, "REFUSED  t  step s3 (still_diverges)\n"
                    return 0, ""

                with mock.patch.object(Path, "lstat", fake_lstat):
                    repair.repair_trace(
                        trace_path, root, {}, {}, out, 1, fake_run,
                        lambda p: ("fail", [{"type": "target_not_found", "stepId": "s3"}]),
                        lambda: None,
                    )
                attempt_dir = out / "repairs" / base.TRACE["id"] / "attempt-1"
                self.assertTrue((attempt_dir / trace_name).is_file())
                self.assertFalse((attempt_dir / params_name).exists())

    def test_repair_trace_refuses_real_symlinked_params(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            trace_path = root / "trace.json"
            trace_path.write_text(json.dumps(base.TRACE), encoding="utf-8")
            secret = root / "secret.json"
            secret.write_text(json.dumps({"TEXT_1": "secret"}), encoding="utf-8")
            params_path = root / "trace.params.json"
            try:
                params_path.symlink_to(secret)
            except OSError as exc:
                self.skipTest(f"cannot create symlink: {exc}")
            out = root / "out"

            def fake_run(args, cwd, env, timeout):
                if args[0] == "claude":
                    return 0, json.dumps({"result": GOOD})
                if "repair" in args:
                    return 1, "REFUSED  t  step s3 (still_diverges)\n"
                return 0, ""

            repair.repair_trace(
                trace_path, root, {}, {}, out, 1, fake_run,
                lambda p: ("fail", [{"type": "target_not_found", "stepId": "s3"}]),
                lambda: None,
            )
            attempt_dir = out / "repairs" / base.TRACE["id"] / "attempt-1"
            self.assertTrue((attempt_dir / "trace.json").is_file())
            self.assertFalse((attempt_dir / "trace.params.json").exists())

    def test_cost_of_guards_non_dict_usage_and_model_usage(self):
        with mock.patch.dict(os.environ, {"MODEL": "sonnet"}, clear=False):
            cost = repair.cost_of({"usage": [], "modelUsage": "bad"})
            self.assertEqual(cost, {
                "model": "sonnet",
                "price_usd": None,
                "turns": None,
                "duration_ms": None,
                "tokens_in": None,
                "tokens_out": None,
                "tokens_cache_read": None,
                "tokens_cache_write": None,
            })
            cost2 = repair.cost_of({
                "usage": "err",
                "modelUsage": ["x"],
                "total_cost_usd": 0.05,
                "num_turns": 1,
                "duration_ms": 500,
            })
            self.assertEqual(cost2["model"], "sonnet")
            self.assertEqual(cost2["price_usd"], 0.05)
            self.assertEqual(cost2["turns"], 1)
            self.assertEqual(cost2["duration_ms"], 500)
            self.assertIsNone(cost2["tokens_in"])
            self.assertIsNone(cost2["tokens_out"])


if __name__ == "__main__":
    unittest.main()
