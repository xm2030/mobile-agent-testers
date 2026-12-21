"""scripts/codex_agent.py and the codex:<model> choice, offline: a stand-in `codex` prints scripted events."""
import json
import os
import plistlib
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

ANDROID = (ROOT / "scripts/android/run_agent.sh").read_text(encoding="utf-8")
ALLOWED = re.search(r'^ALLOWED="([^"]+)"', ANDROID, re.M).group(1)

# Notes what it got (arguments, environment, its CODEX_HOME), then prints the events of $FAKE_DIR/scenario
FAKE_CODEX = r"""#!/usr/bin/env python3
import json, os, sys, time
here = os.environ["FAKE_DIR"]
home = os.environ.get("CODEX_HOME", "")
files = {}
for d, _, names in os.walk(home):
    for n in names:
        p = os.path.join(d, n)
        files[os.path.relpath(p, home)] = open(p).read()
with open(os.path.join(here, "seen.json"), "w") as f:
    json.dump({"argv": sys.argv[1:], "env": dict(os.environ), "home": home, "files": files, "cwd": os.getcwd()}, f)
scenario = open(os.path.join(here, "scenario")).read().split("\n---\n")
for line in scenario[0].splitlines():
    if line.startswith("sleep "):
        time.sleep(float(line[6:]))
    elif line:
        print(line, flush=True)
if os.environ.get("FAKE_REFRESH") and os.path.exists(os.path.join(home, "auth.json")):
    open(os.path.join(home, "auth.json"), "w").write('{"tokens": "refreshed"}')
sys.stderr.write(scenario[1] if len(scenario) > 1 else "")
sys.exit(int(scenario[2]) if len(scenario) > 2 else 0)
"""


def ev(kind, **fields):
    return json.dumps({"type": kind, **fields})


def command(i, cmd="adb shell input tap 1 2"):
    return ev("item.completed", item={"id": f"item_{i}", "type": "command_execution", "command": cmd,
                                     "exit_code": 0, "status": "completed", "aggregated_output": "ok"})


FINISHED = "\n".join([
    ev("thread.started", thread_id="t1"),
    command(1, "python3 scripts/android/screen.py results/anna 01"),
    command(2),
    ev("item.completed", item={"id": "item_3", "type": "file_change", "changes": [{"path": "results/anna/report.md"}]}),
    ev("item.completed", item={"id": "item_4", "type": "agent_message", "text": "Tested sign-up, found 2 issues."}),
    ev("turn.completed", usage={"input_tokens": 1000, "cached_input_tokens": 600, "output_tokens": 50}),
])


class CodexAgent(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.work = self.tmp / "work"
        (self.work / "results").mkdir(parents=True)
        (self.tmp / "codex").write_text(FAKE_CODEX)
        (self.tmp / "codex").chmod(0o755)

    def run_agent(self, scenario=FINISHED, max_turns=400, **env):
        (self.tmp / "scenario").write_text(scenario)
        clean = {k: v for k, v in os.environ.items()
                 if not k.startswith(("OPENAI_", "CODEX_", "ANTHROPIC_", "CLAUDE_", "LLM_", "GITHUB_"))}
        full = {**clean, "FAKE_DIR": str(self.tmp), "PATH": f"{self.tmp}:{os.environ['PATH']}", **env}
        events = self.tmp / "events.jsonl"
        out = subprocess.run([sys.executable, str(ROOT / "scripts/codex_agent.py"), "--allowed", ALLOWED,
                              "--prompt", "Read AGENT_BRIEF.md. PERSONA=anna", "--model", "gpt-test",
                              "--max-turns", str(max_turns), "--events", str(events)],
                             cwd=self.work, env=full, capture_output=True, text=True, timeout=60)
        return out, events

    def seen(self):
        return json.loads((self.tmp / "seen.json").read_text())

    def test_same_commands_and_files_as_claude(self):
        commands, reads, writes = codex_agent.grants(ALLOWED, ROOT)
        scripts = ROOT / "scripts/android"
        self.assertEqual(commands, [["adb"], ["python3", str(scripts / "screen.py")], ["python3", str(scripts / "type.py")]])
        self.assertEqual(reads, ["AGENT_BRIEF.md", "briefs", "personas.json", "bug_report.md"])
        self.assertEqual(writes, ["results"])

    def test_refuses_paths_outside_the_repo(self):
        for allowed in ("Read(/etc/passwd),Write(./results/**)", "Read(../x),Write(./results/**)",
                        "Read(~/.ssh/**),Write(./results/**)", "Read(**/*.md),Write(./results/**)"):
            with self.assertRaises(SystemExit, msg=allowed):
                codex_agent.grants(allowed)

    def test_refuses_repo_root_and_bash_traversal_grants(self):
        for allowed in ("Write(.)", "Write(./.)", "Edit(././**)", "Read(.),Write(./results/**)",
                        "Bash(python3 scripts/../../evil.py:*),Write(./results/**)",
                        "Bash(python3 ../evil.py:*),Write(./results/**)",
                        "Bash(python3 scripts/../scripts/screen.py:*),Write(./results/**)",
                        "Bash(/usr/bin/../../evil:*),Write(./results/**)"):
            with self.assertRaises(SystemExit, msg=allowed):
                codex_agent.grants(allowed, ROOT)

    def test_legitimate_grants_resolve_cleanly(self):
        allowed = ("Bash(adb:*),Bash(python3 ./scripts/android/screen.py:*),"
                   "Read(./AGENT_BRIEF.md),Write(./results/**),Edit(results/notes/**)")
        commands, reads, writes = codex_agent.grants(allowed, ROOT)
        self.assertEqual(commands, [["adb"], ["python3", str((ROOT / "scripts/android/screen.py").resolve())]])
        self.assertEqual(reads, ["AGENT_BRIEF.md"])
        self.assertEqual(writes, ["results", "results/notes"])

    def test_codex_gets_a_locked_down_home(self):
        out, _ = self.run_agent(OPENAI_API_KEY="sk-openai", ANTHROPIC_API_KEY="sk-ant",
                                CLAUDE_CODE_OAUTH_TOKEN="oauth", GITHUB_TOKEN="ghs", ARTIFACT_PASSPHRASE="pass",
                                DB_PASSWORD="pw", GITHUB_ACTIONS="true", ACTIONS_RUNTIME_URL="u", MY_SECRET="s")
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        argv, env, files = seen["argv"], seen["env"], seen["files"]
        self.assertEqual(argv[:2], ["exec", "--json"])
        self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", argv)
        self.assertNotIn("--full-auto", argv)
        self.assertEqual(argv[-1], "Read AGENT_BRIEF.md. PERSONA=anna")
        work = self.work.resolve()
        self.assertEqual(argv[argv.index("--cd") + 1], str(work / "results"))   # the only folder it may write
        self.assertEqual(env["CODEX_API_KEY"], "sk-openai")
        # what Codex never gets, the commands it runs cannot get either
        for name in ("OPENAI_API_KEY", "ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN", "GITHUB_TOKEN", "ARTIFACT_PASSPHRASE",
                     "DB_PASSWORD", "GITHUB_ACTIONS", "ACTIONS_RUNTIME_URL", "MY_SECRET"):
            self.assertNotIn(name, env)
        self.assertIn("PATH", env)
        self.assertEqual(sorted(files), ["config.toml", os.path.join("rules", "agent.rules")])
        self.assertFalse(Path(seen["home"]).exists(), "CODEX_HOME is left behind")
        rules = files[os.path.join("rules", "agent.rules")]
        self.assertIn('prefix_rule(pattern=["adb"], decision="allow")', rules)
        self.assertIn(f'prefix_rule(pattern=["python3", "{work}/scripts/android/type.py"], decision="allow")', rules)
        # by its full path: a screen.py the agent writes under results/ never runs outside the sandbox
        self.assertIn(f'prefix_rule(pattern=["python3", "{work}/scripts/android/screen.py"], decision="allow")', rules)
        self.assertNotIn('"sleep"', rules)   # stays in the sandbox
        self.assertNotIn('"python3"]', rules)   # never python3 alone
        config = files["config.toml"]
        for line in ('approval_policy = "never"', 'sandbox_mode = "workspace-write"', 'web_search = "disabled"',
                     "ignore_default_excludes = false",
                     "network_access = false", "exclude_tmpdir_env_var = true", "exclude_slash_tmp = true",
                     "writable_roots = []", "allow_login_shell = false", 'model = "gpt-test"',
                     "project_doc_max_bytes = 0"):
            self.assertIn(line, config)
        self.assertIn(f'model_instructions_file = "{ROOT / "SYSTEM_PROMPT.md"}"', config)
        if sys.version_info >= (3, 11):
            import tomllib
            parsed = tomllib.loads(config)
            self.assertEqual(parsed["shell_environment_policy"]["exclude"], codex_agent.NOT_FOR_COMMANDS)
            self.assertIn("*KEY*", parsed["shell_environment_policy"]["exclude"])
            self.assertFalse(parsed["sandbox_workspace_write"]["network_access"])
            self.assertIn(str(work), parsed["developer_instructions"])

    def test_codex_with_llm_base_url_writes_custom_provider(self):
        out, _ = self.run_agent(LLM_BASE_URL="https://relay.example.com/v1/responses/", LLM_API_KEY="sk-relay")
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        self.assertEqual(seen["env"]["CODEX_API_KEY"], "sk-relay")
        self.assertNotIn("LLM_API_KEY", seen["env"])
        self.assertNotIn("LLM_BASE_URL", seen["env"])
        cfg = seen["files"]["config.toml"]
        self.assertIn('model_provider = "custom"', cfg)
        self.assertIn('base_url = "https://relay.example.com/v1"', cfg)
        self.assertIn('wire_api = "responses"', cfg)
        self.assertIn('env_key = "CODEX_API_KEY"', cfg)

    def test_codex_with_local_base_url_runs_without_key(self):
        out, _ = self.run_agent(LLM_BASE_URL="http://127.0.0.1:8000")
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        self.assertNotIn("CODEX_API_KEY", seen["env"])
        cfg = seen["files"]["config.toml"]
        self.assertIn('base_url = "http://127.0.0.1:8000/v1"', cfg)
        self.assertNotIn("env_key =", cfg)

    def test_a_chatgpt_sign_in_for_local_runs(self):
        auth = self.tmp / "auth.json"
        auth.write_text('{"tokens": "local"}')
        out, _ = self.run_agent(CODEX_AUTH_FILE=str(auth))
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        self.assertEqual(seen["files"]["auth.json"], '{"tokens": "local"}')
        self.assertNotIn("CODEX_API_KEY", seen["env"])
        self.assertNotIn("CODEX_AUTH_FILE", seen["env"])
        self.assertFalse(Path(seen["home"]).exists())
        self.assertEqual(auth.read_text(), '{"tokens": "local"}')

    def test_a_refreshed_sign_in_is_kept(self):
        auth = self.tmp / "auth.json"
        auth.write_text('{"tokens": "local"}')
        out, _ = self.run_agent(CODEX_AUTH_FILE=str(auth), FAKE_REFRESH="1")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(auth.read_text(), '{"tokens": "refreshed"}')

    def test_a_retry_is_not_a_failure(self):
        retried = "\n".join([ev("thread.started", thread_id="t"), ev("error", message="Reconnecting... 1/5"),
                              command(1), ev("turn.completed", usage={"input_tokens": 1, "output_tokens": 1})])
        out, _ = self.run_agent(retried, OPENAI_API_KEY="k")
        self.assertEqual(json.loads(out.stdout)["subtype"], "success")

    def test_a_bad_grant_stops_cleanly(self):
        with self.assertRaises(SystemExit):
            codex_agent.grants('Bash(python3 "x:*),Write(./results/**)')

    def test_no_key_no_run(self):
        out, _ = self.run_agent()
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("OPENAI_API_KEY", out.stderr)
        self.assertFalse((self.tmp / "seen.json").exists())

    def test_result_reads_like_claude_code(self):
        out, events = self.run_agent(OPENAI_API_KEY="k")
        result = json.loads(out.stdout)
        self.assertEqual(len(out.stdout.strip().splitlines()), 1)
        self.assertEqual((result["subtype"], result["is_error"], result["num_turns"]), ("success", False, 3))
        self.assertEqual(result["usage"], {"input_tokens": 400, "cache_read_input_tokens": 600, "output_tokens": 50})
        self.assertEqual(result["result"], "Tested sign-up, found 2 issues.")
        self.assertEqual(events.read_text(), FINISHED + "\n")
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, self.tmp / "none.txt"), ("finished", {"num_turns": 3}))
        self.assertEqual(ecr_trace.model_of(output), "gpt-test")
        self.assertEqual(map_stats.run_cost(output)["num_turns"], 3)

    def test_stops_after_max_turns(self):
        many = "\n".join([ev("thread.started", thread_id="t")] + [command(i) for i in range(1, 4)] + ["sleep 20"]
                         + [command(9)])
        started = time.time()
        out, events = self.run_agent(many, max_turns=3, OPENAI_API_KEY="k")
        self.assertLess(time.time() - started, 10, "codex was not stopped")
        result = json.loads(out.stdout)
        self.assertEqual((result["subtype"], result["num_turns"]), ("error_max_turns", 3))
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, self.tmp / "none.txt")[0], "max_turns")

    def test_failures_say_what_to_fix(self):
        cases = [
            (ev("turn.failed", error={"message": "Incorrect API key provided: sk-...xx"}), "auth"),
            (ev("error", message="You've hit your usage limit. Try again later."), "usage_limit"),
            (ev("turn.failed", error={"message": "insufficient_quota"}), "credit"),
            (ev("error", message="429 Too Many Requests: rate_limit_exceeded"), "rate_limit"),
        ]
        for event, status in cases:
            out, _ = self.run_agent(f"{event}\n---\nfailed\n---\n1", OPENAI_API_KEY="k")
            result = json.loads(out.stdout)
            self.assertTrue(result["is_error"], event)
            output = self.tmp / "agent-output.json"
            output.write_text(out.stdout)
            self.assertEqual(agent_status.classify(output, self.tmp / "none.txt")[0], status, event)

    def test_codex_that_prints_nothing(self):
        out, _ = self.run_agent("\n---\nError: Not logged in\n---\n1", OPENAI_API_KEY="k")
        result = json.loads(out.stdout)
        self.assertEqual(result["subtype"], "error")
        self.assertIn("Not logged in", out.stderr)
        errors = self.tmp / "errors.txt"
        errors.write_text(out.stderr)
        output = self.tmp / "agent-output.json"
        output.write_text(out.stdout)
        self.assertEqual(agent_status.classify(output, errors)[0], "auth")

    def test_the_secret_to_set_again(self):
        env = dict(os.environ, AGENT_CLI="codex", GITHUB_ACTIONS="true")
        output = self.tmp / "agent-output.json"
        output.write_text(json.dumps({"type": "result", "subtype": "error", "is_error": True,
                                      "result": "Incorrect API key provided"}))
        out = subprocess.run([sys.executable, str(ROOT / "scripts/agent_status.py"), str(output),
                              str(self.tmp / "none.txt"), "anna"], env=env, capture_output=True, text=True)
        self.assertIn("gh secret set OPENAI_API_KEY", out.stdout)


def source(**env):
    clean = {k: v for k, v in os.environ.items()
             if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_", "LLM_", "OPENAI_", "CODEX_", "AGENT_")) and k != "MODEL"}
    script = (f'source "{ROOT / "scripts/llm_env.sh"}" || exit 3; '
              'echo "AGENT_CLI=${AGENT_CLI-}"; echo "CODEX_MODEL=${CODEX_MODEL-<unset>}"; '
              'echo "ANTHROPIC_BASE_URL=${ANTHROPIC_BASE_URL-<unset>}"')
    out = subprocess.run(["bash", "-c", script], env={**clean, **env}, capture_output=True, text=True)
    return out, dict(line.split("=", 1) for line in out.stdout.splitlines() if "=" in line)


class ModelInput(unittest.TestCase):
    def test_codex_prefix_picks_codex(self):
        for model, name in (("codex:gpt-test", "gpt-test"), ("codex", ""), ("codex:", "")):
            out, v = source(MODEL=model, OPENAI_API_KEY="k")
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual((v["AGENT_CLI"], v["CODEX_MODEL"]), ("codex", name), model)
            self.assertEqual(v["ANTHROPIC_BASE_URL"], "<unset>")

    def test_claude_stays_the_default(self):
        for model in ("", "sonnet", "claude-sonnet-5-5", "codexish"):
            out, v = source(MODEL=model)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(v["AGENT_CLI"], "claude", model)

    def test_codex_without_a_key_stops(self):
        out, _ = source(MODEL="codex:gpt-test")
        self.assertEqual(out.returncode, 3)
        self.assertIn("OPENAI_API_KEY", out.stderr)

    def test_codex_with_llm_base_url_configures_custom_provider(self):
        out, v = source(MODEL="codex:gpt-test", LLM_BASE_URL="https://relay.example/v1", LLM_API_KEY="k")
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual((v["AGENT_CLI"], v["CODEX_MODEL"]), ("codex", "gpt-test"))
        self.assertEqual(v["ANTHROPIC_BASE_URL"], "<unset>")
        self.assertIn("through relay.example", out.stdout)

    def test_android_runs_codex_with_the_same_allowed_list(self):
        call = ANDROID[ANDROID.index("agent_run() {"):ANDROID.index("# The map maker's agent")]
        self.assertIn('python3 scripts/codex_agent.py --model "${CODEX_MODEL:-}" --max-turns "$2"', call)
        self.assertIn('--allowed "$ALLOWED"', call)
        self.assertIn('PATH="$PWD/scripts/android/shim:$PATH" python3 scripts/codex_agent.py', call)   # taps still traced
        self.assertEqual(ANDROID.count("claude -p"), 1)
        self.assertEqual(ANDROID.count("agent_run \""), 2)

    def test_ios_and_web_give_both_clis_the_same_allowed_list(self):
        for platform in ("ios", "web"):
            text = (ROOT / f"scripts/{platform}/run_agent.sh").read_text(encoding="utf-8")
            self.assertEqual(text.count('--allowedTools "$ALLOWED"'), 1, platform)
            self.assertEqual(text.count('--allowed "$ALLOWED"'), 2, platform)
            self.assertEqual(text.count("claude -p"), 1, platform)
            self.assertIn('python3 scripts/codex_agent.py --model "${CODEX_MODEL:-}" --max-turns 400', text)


class WebAndIosRun(unittest.TestCase):
    """scripts/{web,ios}/run_agent.sh with model codex:<model>: stand-in browser or simulator, stand-in codex."""

    def test_web_runs_codex_with_its_tools_by_full_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            work, bin_dir = tmp / "work", tmp / "bin"
            bin_dir.mkdir()
            for rel in ("scripts/llm_env.sh", "scripts/web/run_agent.sh", "scripts/codex_agent.py",
                        "scripts/agent_status.py", "scripts/web/gesture.sh", "scripts/web/screen.py",
                        "scripts/web/type.py", "SYSTEM_PROMPT.md"):
                (work / rel).parent.mkdir(parents=True, exist_ok=True)
                (work / rel).write_bytes((ROOT / rel).read_bytes())
            # the browser is faked, every other python3 call is the real one
            (bin_dir / "python3").write_text(
                "#!/usr/bin/env bash\n"
                'if [ "${1:-}" = scripts/web/browser.py ]; then\n'
                '  case "${2:-}" in serve) echo $$ > "$FAKE_DIR/browser.pid"; exec sleep 30 ;;\n'
                '    stop) kill "$(cat "$FAKE_DIR/browser.pid")" 2>/dev/null; exit 0 ;; *) exit 0 ;; esac\n'
                "fi\n"
                f'exec "{sys.executable}" "$@"\n')
            (bin_dir / "python3").chmod(0o755)
            (bin_dir / "codex").write_text(FAKE_CODEX)
            (bin_dir / "codex").chmod(0o755)
            (tmp / "scenario").write_text(FINISHED)
            clean = {k: v for k, v in os.environ.items()
                     if not k.startswith(("OPENAI_", "CODEX_", "ANTHROPIC_", "CLAUDE_", "LLM_", "GITHUB_", "AGENT_"))
                     and k != "MODEL"}
            env = {**clean, "PATH": f"{bin_dir}:{os.environ['PATH']}", "FAKE_DIR": str(tmp),
                   "MODEL": "codex:gpt-test", "OPENAI_API_KEY": "sk-web", "WEB_URL": "http://127.0.0.1:1/",
                   "PERSONA": "anna", "BRIEF": "AGENT_BRIEF.md", "DEVICE": "Small phone", "LOCALE": "en-GB",
                   "WEB_PORT": "1", "RUNNER_TEMP": str(tmp)}
            out = subprocess.run(["bash", "scripts/web/run_agent.sh"], cwd=work, env=env,
                                 capture_output=True, text=True, timeout=120)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
            self.assertIn("anna: finished (3 turns)", out.stdout)
            seen = json.loads((tmp / "seen.json").read_text())
            root = work.resolve()
            rules = seen["files"][os.path.join("rules", "agent.rules")]
            for line in (f'["bash", "{root}/scripts/web/gesture.sh"]', f'["python3", "{root}/scripts/web/screen.py"]',
                         f'["python3", "{root}/scripts/web/type.py"]'):
                self.assertIn(f"prefix_rule(pattern={line}, decision=\"allow\")", rules)
            self.assertNotIn('"sleep"', rules)
            self.assertEqual(seen["argv"][seen["argv"].index("--cd") + 1], str(root / "results"))
            self.assertIn("PLATFORM=web URL=http://127.0.0.1:1/", seen["argv"][-1])
            self.assertEqual(seen["env"]["CODEX_API_KEY"], "sk-web")
            self.assertIn('model = "gpt-test"', seen["files"]["config.toml"])
            result = json.loads((work / "results/agent-output.json").read_text())
            self.assertEqual((result["agent"], result["subtype"]), ("codex", "success"))

    def test_ios_runs_codex_with_its_tools_by_full_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            work, bin_dir = tmp / "work", tmp / "bin"
            bin_dir.mkdir()
            for rel in ("scripts/llm_env.sh", "scripts/ios/run_agent.sh", "scripts/codex_agent.py",
                        "scripts/agent_status.py", "scripts/ios/gesture.sh", "scripts/ios/screen.py",
                        "scripts/ios/type.py", "SYSTEM_PROMPT.md"):
                (work / rel).parent.mkdir(parents=True, exist_ok=True)
                (work / rel).write_bytes((ROOT / rel).read_bytes())
            (work / "app/Demo.app").mkdir(parents=True)
            with open(work / "app/Demo.app/Info.plist", "wb") as f:   # the runner reads the bundle id from it
                plistlib.dump({"CFBundleIdentifier": "com.example.demo"}, f)
            # the simulator is faked (xcrun, the warm-up capture, the 8 s wait), the rest is real
            for name, body in (("xcrun", "exit 0\n"), ("sleep", "exit 0\n"),
                               ("python3", 'if [ "${1:-}" = scripts/ios/screen.py ]; then exit 0; fi\n'
                                           f'exec "{sys.executable}" "$@"\n')):
                (bin_dir / name).write_text("#!/usr/bin/env bash\n" + body)
                (bin_dir / name).chmod(0o755)
            (bin_dir / "codex").write_text(FAKE_CODEX)
            (bin_dir / "codex").chmod(0o755)
            (tmp / "scenario").write_text(FINISHED)
            clean = {k: v for k, v in os.environ.items()
                     if not k.startswith(("OPENAI_", "CODEX_", "ANTHROPIC_", "CLAUDE_", "LLM_", "GITHUB_", "AGENT_"))
                     and k != "MODEL"}
            env = {**clean, "PATH": f"{bin_dir}:{os.environ['PATH']}", "FAKE_DIR": str(tmp),
                   "MODEL": "codex:gpt-test", "OPENAI_API_KEY": "sk-ios", "UDID": "SIM-1", "APP_ID": "com.example.demo",
                   "PERSONA": "anna", "BRIEF": "AGENT_BRIEF.md", "DEVICE": "iPhone 16", "LOCALE": "en-GB",
                   "GEO": "51.5,-0.1", "BLOCK_HOSTS": "", "RUNNER_TEMP": str(tmp)}
            out = subprocess.run(["bash", "scripts/ios/run_agent.sh"], cwd=work, env=env,
                                 capture_output=True, text=True, timeout=120)
            self.assertEqual(out.returncode, 0, out.stdout + out.stderr)
            self.assertIn("anna: finished (3 turns)", out.stdout)
            seen = json.loads((tmp / "seen.json").read_text())
            root = work.resolve()
            rules = seen["files"][os.path.join("rules", "agent.rules")]
            for line in (f'["bash", "{root}/scripts/ios/gesture.sh"]', f'["python3", "{root}/scripts/ios/screen.py"]',
                         f'["python3", "{root}/scripts/ios/type.py"]'):
                self.assertIn(f"prefix_rule(pattern={line}, decision=\"allow\")", rules)
            self.assertNotIn('"sleep"', rules)
            self.assertEqual(seen["argv"][seen["argv"].index("--cd") + 1], str(root / "results"))
            self.assertIn("PLATFORM=ios APP_ID=com.example.demo", seen["argv"][-1])
            self.assertEqual(seen["env"]["CODEX_API_KEY"], "sk-ios")
            self.assertEqual(seen["env"].get("UDID"), "SIM-1")   # the tools find the simulator
            result = json.loads((work / "results/agent-output.json").read_text())
            self.assertEqual((result["agent"], result["subtype"]), ("codex", "success"))

    def test_workflow_installs_codex_only_when_chosen(self):
        wf = (ROOT / ".github/workflows/agent-testers.yml").read_text(encoding="utf-8")
        self.assertIn("if: startsWith(inputs.model, 'codex')", wf)
        self.assertRegex(wf, r"npm install -g --silent @openai/codex@\d+\.\d+\.\d+")
        self.assertEqual(wf.count("if: startsWith(inputs.model, 'codex')"), 3)   # Android, iOS and web
        self.assertEqual(wf.count("startsWith(inputs.model, 'codex') || startsWith(inputs.model, 'openai')"), 3)


class Repair(unittest.TestCase):
    def test_repair_stays_on_claude(self):
        import repair
        calls = []
        proposal, cost = repair.ask_agent("p", {"MODEL": "codex:gpt-test"}, lambda *a: calls.append(a) or (0, ""),
                                          Path(tempfile.mkdtemp()))
        self.assertIsNone(proposal)
        self.assertEqual(calls, [])
        self.assertIn("Claude model", cost["error"])


if __name__ == "__main__":
    unittest.main()
