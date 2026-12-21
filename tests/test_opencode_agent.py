"""scripts/opencode_agent.py and the opencode:<provider>/<model> choice, offline: a stand-in `opencode` prints scripted events."""
import fnmatch
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import agent_status  # noqa: E402
import codex_agent  # noqa: E402
import ecr_trace  # noqa: E402
import map_stats  # noqa: E402
import opencode_agent  # noqa: E402

ANDROID = (ROOT / "scripts/android/run_agent.sh").read_text(encoding="utf-8")
ALLOWED = re.search(r'^ALLOWED="([^"]+)"', ANDROID, re.M).group(1)

# Notes what it got (arguments, environment, its config and the key file it names), then prints the events of
# $FAKE_DIR/scenario
FAKE_OPENCODE = r"""#!/usr/bin/env python3
import json, os, re, sys, time
here = os.environ["FAKE_DIR"]
config = json.load(open(os.environ["OPENCODE_CONFIG"]))
key_file = re.findall(r"\{file:([^}]*)\}", json.dumps(config))
key = open(key_file[0]).read() if key_file else None
with open(os.path.join(here, "seen.json"), "w") as f:
    json.dump({"argv": sys.argv[1:], "env": dict(os.environ), "config": config, "key": key,
               "key_file": key_file[0] if key_file else None, "cwd": os.getcwd()}, f)
scenario = open(os.path.join(here, "scenario")).read().split("\n---\n")
for line in scenario[0].splitlines():
    if line.startswith("sleep "):
        time.sleep(float(line[6:]))
    elif line:
        print(line, flush=True)
sys.stderr.write(scenario[1] if len(scenario) > 1 else "")
sys.exit(int(scenario[2]) if len(scenario) > 2 else 0)
"""


def ev(kind, **fields):
    return json.dumps({"type": kind, "timestamp": 1, "sessionID": "ses_1", **fields})


def tool(i, command="adb shell input tap 1 2", status="completed"):
    return ev("tool_use", part={"id": f"call_{i}", "type": "tool", "tool": "shell",
                                "state": {"status": status, "input": {"command": command}, "output": "ok"}})


def step(input_tokens=10, output=5, reasoning=0, read=0, write=0, cost=0, reason="tool-calls"):
    return ev("step_finish", part={"type": "step-finish", "reason": reason, "cost": cost,
                                   "tokens": {"input": input_tokens, "output": output, "reasoning": reasoning,
                                              "cache": {"read": read, "write": write}}})


FINISHED = "\n".join([
    ev("step_start", part={"type": "step-start"}),
    tool(1, "python3 scripts/android/screen.py results/anna 01"),
    tool(2),
    ev("tool_use", part={"type": "tool", "tool": "write",
                         "state": {"status": "completed", "input": {"path": "results/anna/report.md"}}}),
    step(input_tokens=400, output=40, reasoning=10, read=600, write=200),
    ev("text", part={"type": "text", "text": "Tested sign-up, found 2 issues."}),
    step(input_tokens=2, output=8, read=1200, reason="stop"),
])


def decide(rules, action, resource):
    """OpenCode's documented rules: the last rule whose action and resource match decides, `*` also matches `/`,
    and a shell pattern ending in ` *` also matches the command with no arguments."""
    effect = None
    for r in rules:
        patterns = [r["resource"]]
        if action == "shell" and r["resource"].endswith(" *"):
            patterns.append(r["resource"][:-2])
        if fnmatch.fnmatchcase(action, r["action"]) and any(fnmatch.fnmatchcase(resource, p) for p in patterns):
            effect = r["effect"]
    return effect


class OpenCodeAgent(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.work = self.tmp / "work"
        (self.work / "results").mkdir(parents=True)
        (self.tmp / "opencode").write_text(FAKE_OPENCODE)
        (self.tmp / "opencode").chmod(0o755)

    def run_agent(self, scenario=FINISHED, max_turns=400, model="openrouter/vendor/model-test", **env):
        (self.tmp / "scenario").write_text(scenario)
        clean = {k: v for k, v in os.environ.items()
                 if not k.startswith(("OPENAI_", "CODEX_", "ANTHROPIC_", "CLAUDE_", "LLM_", "GITHUB_", "OPENCODE_",
                                      "XDG_"))}
        full = {**clean, "FAKE_DIR": str(self.tmp), "PATH": f"{self.tmp}:{os.environ['PATH']}", **env}
        events = self.tmp / "events.jsonl"
        out = subprocess.run([sys.executable, str(ROOT / "scripts/opencode_agent.py"), "--allowed", ALLOWED,
                              "--prompt", "Read AGENT_BRIEF.md. PERSONA=anna", "--model", model,
                              "--max-turns", str(max_turns), "--events", str(events)],
                             cwd=self.work, env=full, capture_output=True, text=True, timeout=60)
        return out, events

    def seen(self):
        return json.loads((self.tmp / "seen.json").read_text())

    def rules(self, root=ROOT):
        commands, reads, writes = codex_agent.grants(ALLOWED, root, skip=opencode_agent.SKIP)
        return opencode_agent.permissions(opencode_agent.phone_only(commands), reads, writes)

    def test_same_commands_and_files_as_claude(self):
        rules = self.rules()
        self.assertEqual(rules[0], {"action": "*", "resource": "*", "effect": "deny"})
        allowed = [(r["action"], r["resource"]) for r in rules if r["effect"] == "allow"]
        scripts = ROOT / "scripts/android"
        self.assertEqual([res for action, res in allowed if action == "shell"],
                         ["adb shell *", "adb exec-out *", "adb logcat *", "adb devices *", f"python3 {scripts / 'screen.py'} *", f"python3 {scripts / 'type.py'} *",
                          "sleep *"])   # no ls or mkdir: OpenCode would not keep their paths under results/
        self.assertEqual({res for action, res in allowed if action == "edit"}, {"results", "results/*"})
        self.assertEqual({res for action, res in allowed if action == "read"},
                         {"AGENT_BRIEF.md", "AGENT_BRIEF.md/*", "briefs", "briefs/*", "personas.json",
                          "personas.json/*", "bug_report.md", "bug_report.md/*", "results", "results/*"})
        # the refusals come after every allow rule, so none can lift them
        last_allow = max(i for i, r in enumerate(rules) if r["effect"] == "allow")
        refusals = rules[last_allow + 1:]
        self.assertTrue(all(r["effect"] == "deny" and r["action"] == "shell" for r in refusals))
        self.assertEqual([r["resource"] for r in refusals], ["*>*", "*<*", "*$*", "*`*"])

    def test_what_the_rules_let_through(self):
        rules = self.rules()
        screen = ROOT / "scripts/android/screen.py"
        cases = [
            ("shell", "adb shell input tap 540 1200", "allow"),
            ("shell", "adb logcat -b crash -d -t 40", "allow"),
            ("shell", "adb devices", "allow"),
            ("shell", "adb shell dumpsys connectivity", "allow"),
            ("shell", "adb shell input text install", "allow"),
            ("shell", f"python3 {screen} results/anna 01", "allow"),
            ("shell", f'python3 {ROOT / "scripts/android/type.py"} "anna+test@example.com"', "allow"),
            ("shell", "sleep 2", "allow"),
            ("shell", "adb exec-out screencap -p", "allow"),
            # their paths are not checked: they would reach any folder
            ("shell", "ls -la /tmp", "deny"),
            ("shell", "ls", "deny"),
            ("shell", f"mkdir -p {ROOT}/scripts/android/x", "deny"),
            # files of the runner never leave or arrive through adb, and no other adb server is reached
            ("shell", "adb push /tmp/opencode-home-x/key /sdcard/k", "deny"),
            ("shell", "adb -s emulator-5554 push /tmp/k /sdcard/k", "deny"),
            ("shell", f"adb pull /sdcard/evil.py {ROOT}/scripts/android/screen.py", "deny"),
            ("shell", "adb -H 203.0.113.5 -P 5037 shell input tap 1 2", "deny"),
            ("shell", "adb -H203.0.113.5 devices", "deny"),
            ("shell", "adb -L tcp:203.0.113.5:5037 devices", "deny"),
            ("shell", "adb connect 203.0.113.5:5555", "deny"),
            ("shell", "adb install /tmp/x.apk", "deny"),
            ("shell", "adb restore /tmp/k", "deny"),
            ("shell", "adb sync data", "deny"),
            ("shell", "adb forward tcp:1 tcp:2", "deny"),
            ("shell", "adb reverse tcp:1 tcp:2", "deny"),
            ("shell", f"adb keygen {ROOT}/scripts/android/type.py", "deny"),
            ("shell", f"adb bugreport {screen}", "deny"),
            ("shell", "adb -a nodaemon server start", "deny"),
            ("shell", "adb tcpip 5555", "deny"),
            ("shell", "adb emu kill", "deny"),
            # the rules see the text before the shell reads its quotes
            ("shell", 'adb "push" /tmp/k /sdcard/k', "deny"),
            ("shell", "adb 'push' /tmp/k /sdcard/k", "deny"),
            ("shell", 'adb pu""sh /tmp/k /sdcard/k', "deny"),
            ("shell", "adb p\\ush /tmp/k /sdcard/k", "deny"),
            ("shell", "adb {push,/tmp/k,/sdcard/k}", "deny"),
            ("shell", "adb -s emulator-5554\tpush /tmp/k /sdcard/k", "deny"),
            ("shell", "adb -s x \\\npush /tmp/k /sdcard/k", "deny"),
            ("shell", 'adb "-H" 203.0.113.5 devices', "deny"),
            ("shell", "adb -aH 203.0.113.5 devices", "deny"),
            # a relative script path may be a file the agent wrote: the shell tool takes a working directory
            ("shell", "python3 scripts/android/screen.py results/anna 01", "deny"),
            ("shell", "python3 results/anna/x.py", "deny"),
            ("shell", "python3", "deny"),
            ("shell", "cat .git/config", "deny"),
            ("shell", "printenv", "deny"),
            ("shell", "curl https://example.com", "deny"),
            ("shell", "adb shell echo hi > scripts/android/screen.py", "deny"),
            ("shell", "adb shell input text x 2>&1", "deny"),
            ("shell", "adb pull /sdcard/x < /dev/null", "deny"),
            ("shell", "adb shell echo $HOME", "deny"),
            ("shell", "adb shell echo ${PATH}", "deny"),
            ("shell", "adb shell echo `id`", "deny"),
            ("read", "AGENT_BRIEF.md", "allow"),
            ("read", "briefs/reproduce.md", "allow"),
            ("read", "results/anna/01.png", "allow"),
            ("read", ".git/config", "deny"),
            ("read", "scripts/llm_env.sh", "deny"),
            ("edit", "results/anna/report.md", "allow"),
            ("edit", "scripts/android/screen.py", "deny"),
            ("edit", "AGENT_BRIEF.md", "deny"),
            ("webfetch", "https://example.com", "deny"),
            ("subagent", "general", "deny"),
            ("skill", "anything", "deny"),
            ("external_directory", "/etc/*", "deny"),
        ]
        for action, resource, effect in cases:
            self.assertEqual(decide(rules, action, resource), effect, (action, resource))

    def test_refuses_paths_outside_the_repo(self):
        for allowed in ("Read(/etc/passwd),Write(./results/**)", "Read(../x),Write(./results/**)",
                        "Read(~/.ssh/**),Write(./results/**)", "Read(**/*.md),Write(./results/**)",
                        "Bash(python3 scripts/../../evil.py:*),Write(./results/**)", "Write(./)"):
            with self.assertRaises(SystemExit, msg=allowed) as stop:
                codex_agent.grants(allowed, skip=opencode_agent.SKIP, who="opencode_agent")
            self.assertIn("opencode_agent:", str(stop.exception))

    def test_a_bad_grant_stops_cleanly(self):
        with self.assertRaises(SystemExit):
            codex_agent.grants('Bash(python3 "x:*),Write(./results/**)', skip=opencode_agent.SKIP)

    def test_a_repository_path_the_rules_cannot_match(self):
        odd = self.tmp / "my repo[1]"
        (odd / "results").mkdir(parents=True)
        (self.tmp / "scenario").write_text(FINISHED)
        out = subprocess.run([sys.executable, str(ROOT / "scripts/opencode_agent.py"), "--allowed", ALLOWED,
                              "--prompt", "p", "--model", "openrouter/m"], cwd=odd, capture_output=True, text=True,
                             env={**os.environ, "FAKE_DIR": str(self.tmp), "PATH": f"{self.tmp}:{os.environ['PATH']}"},
                             timeout=60)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("no space, quote or glob character", out.stderr)
        self.assertFalse((self.tmp / "seen.json").exists())

    def test_opencode_gets_a_locked_down_setup(self):
        out, _ = self.run_agent(LLM_API_KEY="sk-provider", OPENAI_API_KEY="sk-openai", ANTHROPIC_API_KEY="sk-ant",
                                CLAUDE_CODE_OAUTH_TOKEN="oauth", GITHUB_TOKEN="ghs", ARTIFACT_PASSPHRASE="pass",
                                DB_PASSWORD="pw", GITHUB_ACTIONS="true", ACTIONS_RUNTIME_URL="u", MY_SECRET="s",
                                OPENCODE_CONFIG_CONTENT='{"permissions": []}', OPENCODE_SERVER_PASSWORD="x")
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        argv, env, config = seen["argv"], seen["env"], seen["config"]
        work = self.work.resolve()
        # a private server: never the user's background service, which has the user's config
        self.assertEqual(argv[:6], ["run", "--standalone", "--archived", "--format", "json", "--agent"])
        self.assertEqual(argv[argv.index("--agent") + 1], "tester")
        self.assertEqual(argv[argv.index("--model") + 1], "openrouter/vendor/model-test")
        self.assertEqual(argv[-1], "Read AGENT_BRIEF.md. PERSONA=anna")
        self.assertNotIn("--auto", argv)
        self.assertEqual(seen["cwd"], str(work))
        # the key reaches OpenCode in a file, never in an environment
        self.assertEqual(seen["key"], "sk-provider")
        self.assertEqual(config["providers"], {"openrouter": {"settings": {"apiKey": "{file:" + seen["key_file"] + "}"}}})
        self.assertNotIn("sk-provider", json.dumps(env))
        for name in ("LLM_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "GITHUB_TOKEN",
                     "ARTIFACT_PASSPHRASE", "DB_PASSWORD", "GITHUB_ACTIONS", "ACTIONS_RUNTIME_URL", "MY_SECRET",
                     "OPENCODE_CONFIG_CONTENT", "OPENCODE_SERVER_PASSWORD"):
            self.assertNotIn(name, env)
        self.assertIn("PATH", env)
        home = Path(env["OPENCODE_CONFIG"]).parent
        self.assertFalse(home.exists(), "the throwaway folder is left behind")
        self.assertTrue(seen["key_file"].startswith(str(home)))
        for name in ("XDG_CONFIG_HOME", "XDG_DATA_HOME", "XDG_STATE_HOME", "XDG_CACHE_HOME"):
            self.assertTrue(env[name].startswith(str(home)), name)
        for name in ("OPENCODE_DISABLE_PROJECT_CONFIG", "OPENCODE_DISABLE_CLAUDE_CODE", "OPENCODE_DISABLE_AUTOUPDATE"):
            self.assertEqual(env[name], "1", name)
        self.assertEqual(config["update"], "disable")
        self.assertIs(config["snapshots"], False)
        self.assertNotIn("mcp", config)
        self.assertNotIn("plugin", config)
        agent = config["agents"]["tester"]
        self.assertEqual(agent["mode"], "primary")
        self.assertNotIn("steps", agent)   # see test_stops_after_max_turns
        self.assertEqual(agent["permissions"], self.rules(work))
        self.assertNotIn("ls ...", agent["system"])
        self.assertTrue(agent["system"].startswith((ROOT / "SYSTEM_PROMPT.md").read_text(encoding="utf-8").strip()))
        self.assertIn(f"python3 {work}/scripts/android/screen.py ...", agent["system"])
        self.assertIn(f"{work}/results/<persona>/", agent["system"])

    def test_a_local_run_keeps_the_opencode_sign_in(self):
        mine = str(self.tmp / "my-data")
        out, _ = self.run_agent(XDG_DATA_HOME=mine)
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        self.assertEqual(seen["env"]["XDG_DATA_HOME"], mine)   # where OpenCode keeps its sign-in
        self.assertNotIn("providers", seen["config"])
        self.assertIsNone(seen["key"])
        self.assertTrue(seen["env"]["XDG_CONFIG_HOME"].startswith(str(Path(seen["env"]["OPENCODE_CONFIG"]).parent)))

    def test_the_model_names_its_provider(self):
        for model in ("kimi-k3", "/kimi-k3", "opencode-go/"):
            out, _ = self.run_agent(model=model, LLM_API_KEY="k")
            self.assertNotEqual(out.returncode, 0, model)
            self.assertIn("provider/model", out.stderr)
            self.assertFalse((self.tmp / "seen.json").exists())

    def test_result_reads_like_claude_code(self):
        out, events = self.run_agent(LLM_API_KEY="k")
        result = json.loads(out.stdout)
        self.assertEqual(len(out.stdout.strip().splitlines()), 1)
        self.assertEqual((result["subtype"], result["is_error"], result["num_turns"]), ("success", False, 3))
        self.assertEqual(result["usage"], {"input_tokens": 402, "cache_creation_input_tokens": 200,
                                           "cache_read_input_tokens": 1800, "output_tokens": 58})
        self.assertEqual(result["result"], "Tested sign-up, found 2 issues.")
        self.assertNotIn("total_cost_usd", result)   # 0 on a subscription
        self.assertEqual(events.read_text(), FINISHED + "\n")
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, self.tmp / "none.txt"), ("finished", {"num_turns": 3}))
        self.assertEqual(ecr_trace.model_of(output), "openrouter/vendor/model-test")
        self.assertEqual(map_stats.run_cost(output)["num_turns"], 3)

    def test_a_priced_run_shows_its_cost(self):
        priced = "\n".join([tool(1), step(cost=0.25), ev("text", part={"text": "done"}), step(cost=0.5, reason="stop")])
        out, _ = self.run_agent(priced, LLM_API_KEY="k")
        result = json.loads(out.stdout)
        self.assertEqual(result["total_cost_usd"], 0.75)
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, self.tmp / "none.txt"),
                         ("finished", {"num_turns": 1, "total_cost_usd": 0.75}))

    def test_stops_after_max_turns(self):
        many = "\n".join([tool(i) for i in range(1, 4)] + ["sleep 20"] + [tool(9)])
        started = time.time()
        out, _ = self.run_agent(many, max_turns=3, LLM_API_KEY="k")
        self.assertLess(time.time() - started, 10, "opencode was not stopped")
        result = json.loads(out.stdout)
        self.assertEqual((result["subtype"], result["num_turns"]), ("error_max_turns", 3))
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, self.tmp / "none.txt")[0], "max_turns")

    def test_failures_say_what_to_fix(self):
        cases = [
            ({"type": "provider.auth", "message": "Invalid credential", "status": 401}, "auth"),
            ({"type": "provider.auth", "message": "This API key has expired."}, "auth"),
            ({"type": "provider.api", "message": "Payment required", "status": 402}, "credit"),
            ({"type": "provider.api", "message": "Slow down", "status": 429}, "rate_limit"),
            ({"type": "provider.api", "message": "Busy", "status": 529}, "overloaded"),
            ({"type": "provider.no-route", "message": "Model unavailable: x/y"}, "error"),
        ]
        for error, status in cases:
            scenario = "\n".join([ev("step_start", part={}), ev("error", error=error)]) + "\n---\n\n---\n1"
            out, _ = self.run_agent(scenario, LLM_API_KEY="k")
            result = json.loads(out.stdout)
            self.assertTrue(result["is_error"], error)
            self.assertIn(error["message"], result["result"])
            output = self.tmp / "agent-output.json"
            output.write_text(out.stdout)
            self.assertEqual(agent_status.classify(output, self.tmp / "none.txt")[0], status, error)

    def test_an_error_after_a_step_still_fails(self):
        scenario = "\n".join([tool(1), step(), ev("error", error={"type": "provider.api", "message": "boom"})])
        out, _ = self.run_agent(scenario, LLM_API_KEY="k")
        self.assertEqual(json.loads(out.stdout)["subtype"], "error")

    def test_opencode_that_prints_nothing(self):
        out, _ = self.run_agent("\n---\nError: Not logged in\n---\n1", LLM_API_KEY="k")
        result = json.loads(out.stdout)
        self.assertEqual(result["subtype"], "error")
        self.assertIn("Not logged in", out.stderr)
        errors = self.tmp / "errors.txt"
        errors.write_text(out.stderr)
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, errors)[0], "auth")

    def test_an_empty_answer_with_no_command_is_not_a_success(self):
        out, _ = self.run_agent(step(reason="stop"))
        result = json.loads(out.stdout)
        self.assertEqual((out.returncode, result["subtype"]), (1, "error"))
        self.assertIn("no command and no answer", result["result"])

    def test_the_secret_to_set_again(self):
        env = dict(os.environ, AGENT_CLI="opencode", GITHUB_ACTIONS="true")
        env.pop("LLM_BASE_URL", None)
        output = self.tmp / "agent-output.json"
        output.write_text(json.dumps({"type": "result", "subtype": "error", "is_error": True,
                                      "result": "OpenCode error provider.auth, HTTP 401: Invalid credential"}))
        out = subprocess.run([sys.executable, str(ROOT / "scripts/agent_status.py"), str(output),
                              str(self.tmp / "none.txt"), "anna"], env=env, capture_output=True, text=True)
        self.assertIn("gh secret set LLM_API_KEY", out.stdout)
        # no credit: the hint names this secret, not a Claude token
        output.write_text(json.dumps({"type": "result", "subtype": "error", "is_error": True,
                                      "result": "OpenCode error provider.api, HTTP 402: Payment required"}))
        out = subprocess.run([sys.executable, str(ROOT / "scripts/agent_status.py"), str(output),
                              str(self.tmp / "none.txt"), "anna"], env=env, capture_output=True, text=True)
        self.assertIn("LLM_API_KEY secret has no credit left", out.stdout)
        self.assertNotIn("CLAUDE_CODE_OAUTH_TOKEN", out.stdout)


def source(**env):
    clean = {k: v for k, v in os.environ.items()
             if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_", "LLM_", "OPENAI_", "CODEX_", "AGENT_", "OPENCODE_",
                                  "GITHUB_")) and k != "MODEL"}
    script = (f'source "{ROOT / "scripts/llm_env.sh"}" || exit 3; '
              'echo "AGENT_CLI=${AGENT_CLI-}"; echo "OPENCODE_MODEL=${OPENCODE_MODEL-<unset>}"; '
              'echo "ANTHROPIC_BASE_URL=${ANTHROPIC_BASE_URL-<unset>}"')
    out = subprocess.run(["bash", "-c", script], env={**clean, **env}, capture_output=True, text=True)
    return out, dict(line.split("=", 1) for line in out.stdout.splitlines() if "=" in line)


class ModelInput(unittest.TestCase):
    def test_opencode_prefix_picks_opencode(self):
        for model, name in (("opencode:openrouter/vendor/model", "openrouter/vendor/model"),
                            ("opencode:opencode-go/kimi-k3", "opencode-go/kimi-k3")):
            out, v = source(MODEL=model, LLM_API_KEY="k", GITHUB_ACTIONS="true")
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual((v["AGENT_CLI"], v["OPENCODE_MODEL"]), ("opencode", name), model)
            self.assertEqual(v["ANTHROPIC_BASE_URL"], "<unset>")

    def test_claude_stays_the_default(self):
        for model in ("", "sonnet", "opencodeish"):
            out, v = source(MODEL=model)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(v["AGENT_CLI"], "claude", model)

    def test_the_model_names_its_provider(self):
        for model in ("opencode", "opencode:", "opencode:kimi-k3", "opencode:/kimi", "opencode:go/"):
            out, _ = source(MODEL=model, LLM_API_KEY="k")
            self.assertEqual(out.returncode, 3, model)
            self.assertIn("opencode:<provider>/<model>", out.stderr)

    def test_no_key_on_github_stops(self):
        out, _ = source(MODEL="opencode:openrouter/m", GITHUB_ACTIONS="true")
        self.assertEqual(out.returncode, 3)
        self.assertIn("LLM_API_KEY", out.stderr)

    def test_no_key_on_a_local_run_uses_the_sign_in(self):
        out, v = source(MODEL="opencode:opencode-go/kimi-k3")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(v["AGENT_CLI"], "opencode")

    def test_opencode_with_llm_base_url_stops(self):
        out, _ = source(MODEL="opencode:openrouter/m", LLM_API_KEY="k", LLM_BASE_URL="https://x.example/anthropic")
        self.assertEqual(out.returncode, 3)
        self.assertIn("llm_base_url", out.stderr)

    def test_android_runs_opencode_with_the_same_allowed_list(self):
        call = ANDROID[ANDROID.index("agent_run() {"):ANDROID.index("# The map maker's agent")]
        self.assertIn('python3 scripts/opencode_agent.py --model "$OPENCODE_MODEL" --max-turns "$2"', call)
        self.assertEqual(call.count('--allowed "$ALLOWED"'), 2)
        self.assertIn('PATH="$PWD/scripts/android/shim:$PATH" python3 scripts/opencode_agent.py', call)   # taps traced
        self.assertIn('[ "${AGENT_CLI:-claude}" = claude ]; then', ANDROID)   # no Haiku step but on Claude Code

    def test_ios_and_web_refuse_opencode_for_now(self):
        for platform, guard in (("ios", '"$AGENT_CLI" = opencode'), ("web", '"$AGENT_CLI" = opencode')):
            text = (ROOT / f"scripts/{platform}/run_agent.sh").read_text(encoding="utf-8")
            self.assertLess(text.index(f"if [ {guard} ]; then"), text.index("claude -p"), platform)

    def test_workflow_installs_a_checked_opencode_only_when_chosen(self):
        wf = (ROOT / ".github/workflows/agent-testers.yml").read_text(encoding="utf-8")
        step = wf[wf.index("- name: OpenCode (model opencode:<provider>/<model>)"):]
        step = step[:step.index("\n      - ", 1)]
        self.assertIn("if: startsWith(inputs.model, 'opencode')", step)
        self.assertRegex(step, r"OPENCODE_VERSION: \d+\.\d+\.\d+\n")
        self.assertRegex(step, r"OPENCODE_SHA256: [0-9a-f]{64}\n")
        self.assertIn('sha256sum -c --quiet -', step)
        self.assertLess(step.index("sha256sum"), step.index("tar -xzf"))   # checked before it is unpacked
        self.assertIn("LLM_API_KEY: ${{ (inputs.replay_traces == '' || inputs.repair != '') && secrets.LLM_API_KEY", wf)


class Repair(unittest.TestCase):
    def test_repair_stays_on_claude(self):
        import repair
        calls = []
        proposal, cost = repair.ask_agent("p", {"MODEL": "opencode:openrouter/m"},
                                          lambda *a: calls.append(a) or (0, ""), Path(tempfile.mkdtemp()))
        self.assertIsNone(proposal)
        self.assertEqual(calls, [])
        self.assertIn("model opencode runs the testers only", cost["error"])


if __name__ == "__main__":
    unittest.main()
