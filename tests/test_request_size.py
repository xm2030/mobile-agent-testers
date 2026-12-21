"""scripts/request_size.py, offline: a stand-in `claude` sends a request to the script's stand-in API."""
import http.server
import json
import os
import socket
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.request
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import request_size  # noqa: E402

# Sends what Claude Code sends, built from its own arguments, and notes the environment it got
FAKE_CLAUDE = r"""#!/usr/bin/env python3
import json, os, sys, urllib.request
here = os.path.dirname(os.path.abspath(__file__))
args = sys.argv[1:]
if args == ["--version"]:
    print("9.9.9 (Claude Code)"); sys.exit(0)
with open(os.path.join(here, "seen.json"), "w") as f:
    json.dump({"env": dict(os.environ), "cwd": os.getcwd(), "cwd_files": os.listdir("."), "args": args}, f)
if os.environ.get("FAKE_SEND_NOTHING") or os.path.exists(os.path.join(here, "send-nothing")):
    sys.exit(1)
opt = lambda name, default: args[args.index(name) + 1] if name in args else default
body = {"model": "claude-test", "stream": True,
        "system": [{"type": "text", "text": "x-anthropic-billing-header: cc_version=9.9.9"},
                   {"type": "text", "text": opt("--system-prompt", "You are Claude Code. " * 40)}],
        "tools": [{"name": t, "description": "d" * 100, "input_schema": {}} for t in opt("--tools", "Agent,Bash,Glob,Grep,Read,Write").split(",")],
        "messages": [{"role": "user", "content": [{"type": "text", "text": "<system-reminder>r</system-reminder>"},
                                                   {"type": "text", "text": opt("-p", "")}]}]}
small = {"model": "claude-test", "max_tokens": 1, "messages": [{"role": "user", "content": "title"}]}
for b in (small, body):
    req = urllib.request.Request(os.environ["ANTHROPIC_BASE_URL"] + "/v1/messages?beta=true",
                                 data=json.dumps(b).encode(), headers={"content-type": "application/json"})
    reply = urllib.request.urlopen(req).read().decode()
    assert "OK" in reply, reply
print(json.dumps({"type": "result", "result": "OK"}))
"""


class RequestSize(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.claude = self.tmp / "claude"
        self.claude.write_text(FAKE_CLAUDE)
        self.claude.chmod(0o755)

    def run_script(self, *args, **env):
        full = dict(os.environ, **env)
        return subprocess.run([sys.executable, str(ROOT / "scripts/request_size.py"), "--claude", str(self.claude), *args],
                              cwd=ROOT, env=full, capture_output=True, text=True, timeout=60)

    def seen(self):
        return json.loads((self.tmp / "seen.json").read_text())

    def test_sizes_each_part_and_who_owns_it(self):
        out_json = self.tmp / "sizes.json"
        out = self.run_script("--json", str(out_json))
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out_json.read_text())
        owners = {p["part"]: p["owner"] for p in data["parts"]}
        self.assertEqual(owners["system: SYSTEM_PROMPT.md"], "ours")
        self.assertEqual(owners["message: the opening prompt"], "ours")
        self.assertEqual(owners["system: Claude Code's own lines"], "claude_code")
        self.assertEqual(owners["message: Claude Code's reminders"], "claude_code")
        tools, system_prompt = request_size.agent_settings()
        self.assertEqual(data["tools"], tools.split(","))
        self.assertEqual([p for p in owners if p.startswith("tool: ")], [f"tool: {t}" for t in tools.split(",")])
        sizes = {p["part"]: p["chars"] for p in data["parts"]}
        self.assertEqual(sizes["system: SYSTEM_PROMPT.md"], len(system_prompt))
        self.assertEqual(data["claude_code"], "9.9.9")
        self.assertEqual(data["model"], "claude-test")   # the agent's request, not the small side one
        self.assertEqual(data["fixed_tokens_estimate"],
                         round(sum(p["chars"] for p in data["parts"]) / request_size.CHARS_PER_TOKEN))
        self.assertIn("Claude Code 9.9.9", out.stdout)

    def test_claude_code_defaults(self):
        out_json = self.tmp / "sizes.json"
        out = self.run_script("--claude-code-defaults", "--json", str(out_json))
        self.assertEqual(out.returncode, 0, out.stderr)
        args = self.seen()["args"]
        self.assertNotIn("--tools", args)
        self.assertNotIn("--system-prompt", args)
        data = json.loads(out_json.read_text())
        self.assertEqual(data["setup"], "claude_code_defaults")
        self.assertEqual(data["tools"], ["Agent", "Bash", "Glob", "Grep", "Read", "Write"])
        owners = {p["part"]: p["owner"] for p in data["parts"]}
        self.assertNotIn("system: SYSTEM_PROMPT.md", owners)
        self.assertEqual(owners["message: the opening prompt"], "ours")
        self.assertIn("Claude Code's defaults", out.stdout)

    def test_uses_the_agents_flags(self):
        self.assertEqual(self.run_script().returncode, 0)
        args = self.seen()["args"]
        tools, system_prompt = request_size.agent_settings()
        self.assertEqual(args[args.index("--tools") + 1], tools)
        self.assertEqual(args[args.index("--system-prompt") + 1], system_prompt)
        self.assertEqual(args[args.index("--max-turns") + 1], "1")

    def test_never_uses_a_real_key_or_your_own_setup(self):
        out = self.run_script(ANTHROPIC_API_KEY="sk-ant-real", CLAUDE_CODE_OAUTH_TOKEN="oauth-real",
                              ANTHROPIC_AUTH_TOKEN="auth-real",
                              ANTHROPIC_BASE_URL="https://api.anthropic.com", CLAUDE_CONFIG_DIR=str(Path.home() / ".claude"))
        self.assertEqual(out.returncode, 0, out.stderr)
        seen = self.seen()
        env = seen["env"]
        self.assertEqual(env["ANTHROPIC_API_KEY"], "stand-in-not-a-key")
        self.assertNotIn("CLAUDE_CODE_OAUTH_TOKEN", env)
        self.assertNotIn("ANTHROPIC_AUTH_TOKEN", env)
        self.assertTrue(env["ANTHROPIC_BASE_URL"].startswith("http://127.0.0.1:"))
        for key in ("HOME", "CLAUDE_CONFIG_DIR"):
            self.assertNotEqual(env[key], os.environ.get(key))
            self.assertFalse(Path(env[key]).exists(), f"{key} folder is left behind")
        self.assertEqual(seen["cwd_files"], [])
        self.assertNotEqual(Path(seen["cwd"]).resolve(), ROOT)

    def test_prints_counts_not_text(self):
        out = self.run_script()
        _, system_prompt = request_size.agent_settings()
        for text in (system_prompt.splitlines()[2], "PERSONA=anna", "system-reminder"):
            self.assertNotIn(text, out.stdout + out.stderr)

    def test_says_so_when_no_request_came(self):
        (self.tmp / "send-nothing").write_text("")
        out = self.run_script()
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("sent no request", out.stderr)

    def test_a_cli_that_never_stops(self):
        self.claude.write_text("#!/usr/bin/env python3\nimport time\ntime.sleep(30)\n")
        with self.assertRaises(SystemExit) as stop:
            request_size.record(str(self.claude), "sonnet", "Bash", "prompt", timeout=1)
        self.assertIn("did not stop within 1 s", str(stop.exception))

    def test_missing_cli(self):
        out = subprocess.run([sys.executable, str(ROOT / "scripts/request_size.py"), "--claude", "no-such-claude-cli"],
                             cwd=ROOT, capture_output=True, text=True)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("not on PATH", out.stderr)

    def test_compares_with_a_real_run(self):
        run = self.tmp / "agent-output.json"
        run.write_text(json.dumps({"type": "result", "num_turns": 4, "usage": {
            "input_tokens": 40, "cache_read_input_tokens": 60000, "cache_creation_input_tokens": 20000}}))
        out_json = self.tmp / "sizes.json"
        out = self.run_script("--agent-output", str(run), "--json", str(out_json))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("20,010 prompt tokens on average over 4 turns", out.stdout)
        data = json.loads(out_json.read_text())
        fixed, own = data["fixed_tokens_estimate"], data["claude_code_tokens_estimate"]
        self.assertIn(f"the fixed part is {fixed * 100 // 20010}% of it, Claude Code's own {own * 100 // 20010}%",
                      out.stdout)
        self.assertEqual((data["run_turns"], data["run_prompt_tokens_per_turn"]), (4, 20010))

    def test_real_run_without_token_counts(self):
        for content in ("not json", json.dumps({"num_turns": 0, "usage": {}}),
                        json.dumps({"num_turns": 3, "usage": {"input_tokens": "many"}})):
            run = self.tmp / "agent-output.json"
            run.write_text(content)
            self.assertIsNone(request_size.run_tokens(run))
        out = self.run_script("--agent-output", str(self.tmp / "missing.json"))
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("no token counts", out.stdout)

    def test_run_tokens_reads_the_list_form(self):
        run = self.tmp / "agent-output.json"
        run.write_text(json.dumps([{"type": "system"}, {"type": "result", "num_turns": 2,
                                                        "usage": {"input_tokens": 10, "cache_read_input_tokens": 90}}]))
        self.assertEqual(request_size.run_tokens(run), (2, 100))


class RequestSizeGuards(unittest.TestCase):
    def test_agent_settings_passes_llm_env_as_positional_arg(self):
        tricky_root = Path('/tmp/repo$(touch pwned)"`id`')
        fake_result = subprocess.CompletedProcess(["bash"], 0, stdout="Bash\0You are helpful.", stderr="")
        with mock.patch.object(request_size, "ROOT", tricky_root), \
             mock.patch.object(request_size.subprocess, "run", return_value=fake_result) as mock_run:
            tools, prompt = request_size.agent_settings()
        self.assertEqual((tools, prompt), ("Bash", "You are helpful."))
        cmd = mock_run.call_args[0][0]
        self.assertEqual(cmd[:2], ["bash", "-c"])
        self.assertIn('"$1"', cmd[2])
        self.assertNotIn("$(touch pwned)", cmd[2])
        self.assertEqual(cmd[3], "_")
        self.assertEqual(cmd[4], str(tricky_root / "scripts/llm_env.sh"))

    def test_parts_handles_none_and_non_dict_entries(self):
        for non_dict in ([], "x", None, 42):
            self.assertEqual(request_size.parts(non_dict, "my sys"), [])

        body = {
            "system": [None, 42, "raw", {"type": "text", "text": None}, {"type": "text", "text": "my sys"}],
            "tools": [None, "bad", {"name": "Bash", "description": "run"}],
            "messages": [
                None,
                "bad",
                {
                    "role": "user",
                    "content": [
                        None,
                        123,
                        {"type": "text", "text": None},
                        {"type": "text", "text": request_size.PROMPT},
                    ],
                },
            ],
        }
        rows = request_size.parts(body, "my sys")
        by_part = {name: (owner, chars) for name, owner, chars in rows}
        self.assertEqual(by_part["system: SYSTEM_PROMPT.md"], ("ours", len("my sys")))
        self.assertEqual(by_part["tool: Bash"][0], "claude_code")
        self.assertEqual(by_part["message: the opening prompt"], ("ours", len(request_size.PROMPT)))

        malformed = {"system": 123, "tools": "bad", "messages": {"not": "a list"}}
        self.assertEqual(request_size.parts(malformed, "my sys"), [])

    def test_run_tokens_rejects_booleans(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "agent-output.json"
            cases = [
                {"num_turns": True, "usage": {"input_tokens": 10}},
                {"num_turns": 2, "usage": {"input_tokens": True}},
                {"num_turns": 2, "usage": {"input_tokens": 10, "cache_read_input_tokens": False}},
                {"num_turns": 2, "usage": {"input_tokens": 10, "cache_creation_input_tokens": True}},
                {"num_turns": True, "usage": {"input_tokens": True}},
            ]
            for payload in cases:
                path.write_text(json.dumps(payload), encoding="utf-8")
                self.assertIsNone(request_size.run_tokens(path), f"expected None for {payload!r}")

    def test_stub_do_post_handles_non_dict_json_and_bad_content_length(self):
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), request_size.Stub)
        server.requests = []
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            url = f"http://127.0.0.1:{server.server_port}/v1/messages"
            for payload in (b"[]", b'"hello"', b"123"):
                req = urllib.request.Request(url, data=payload, headers={"content-type": "application/json"})
                with urllib.request.urlopen(req, timeout=5) as resp:
                    self.assertEqual(resp.status, 200)
                    reply = json.loads(resp.read().decode("utf-8"))
                self.assertEqual(reply["model"], "stub")
                self.assertEqual(server.requests[-1], ("/v1/messages", {}))

            for bad_len in ("not-a-number", "-5"):
                with socket.create_connection(("127.0.0.1", server.server_port), timeout=5) as sock:
                    sock.sendall(
                        f"POST /v1/messages HTTP/1.1\r\nHost: 127.0.0.1\r\nContent-Length: {bad_len}\r\n"
                        f"Connection: close\r\n\r\n".encode("ascii")
                    )
                    response = sock.recv(4096)
                self.assertTrue(response.startswith(b"HTTP/1.0 200 OK"), response)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
