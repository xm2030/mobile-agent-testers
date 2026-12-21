"""scripts/openai_agent.py and openai:<model> / openai-responses:<model>, offline with a local HTTP server."""
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import agent_status  # noqa: E402
import ecr_trace  # noqa: E402
import map_stats  # noqa: E402
import openai_agent  # noqa: E402

ANDROID = (ROOT / "scripts/android/run_agent.sh").read_text(encoding="utf-8")
ALLOWED = re.search(r'^ALLOWED="([^"]+)"', ANDROID, re.M).group(1)

PNG_1X1 = (b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01"
           b"\x08\x06\x00\x00\x00\x1f\x15c4\x00\x00\x00\rIDATx\x9cc`\x00\x00\x00\x02"
           b"\x00\x01H\xaf\xa4q\x00\x00\x00\x00IEND\xaeB`\x82")


class _MockServer:
    def __init__(self, handler):
        self.requests = []
        self.handler = handler
        outer = self

        class H(BaseHTTPRequestHandler):
            def do_POST(self):
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length).decode("utf-8")
                body = json.loads(raw) if raw else {}
                outer.requests.append({"path": self.path, "auth": self.headers.get("Authorization"),
                                       "ua": self.headers.get("User-Agent"), "body": body})
                code, resp = outer.handler(self.path, body, len(outer.requests))
                encoded = json.dumps(resp).encode("utf-8")
                self.send_response(code)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(encoded)))
                self.end_headers()
                self.wfile.write(encoded)

            def log_message(self, *a):
                pass

        self.srv = HTTPServer(("127.0.0.1", 0), H)
        self.port = self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    @property
    def base_url(self):
        return f"http://127.0.0.1:{self.port}/v1"

    def close(self):
        self.srv.shutdown()
        self.srv.server_close()


class EndpointResolution(unittest.TestCase):
    def test_auto_picks_chat_and_switches_on_responses_suffix(self):
        self.assertEqual(openai_agent.resolve_endpoint("", "auto"),
                         ("chat", "https://api.openai.com/v1/chat/completions"))
        self.assertEqual(openai_agent.resolve_endpoint("http://127.0.0.1:8000", "auto"),
                         ("chat", "http://127.0.0.1:8000/v1/chat/completions"))
        self.assertEqual(openai_agent.resolve_endpoint("https://relay.example/api/v1/chat/completions", "auto"),
                         ("chat", "https://relay.example/api/v1/chat/completions"))
        self.assertEqual(openai_agent.resolve_endpoint("https://relay.example/v1/responses/", "auto"),
                         ("responses", "https://relay.example/v1/responses"))

    def test_explicit_wire_api_overrides_and_normalizes(self):
        self.assertEqual(openai_agent.resolve_endpoint("http://localhost:11434/v1", "responses"),
                         ("responses", "http://localhost:11434/v1/responses"))
        self.assertEqual(openai_agent.resolve_endpoint("https://relay.example/v1/responses", "chat"),
                         ("chat", "https://relay.example/v1/chat/completions"))

    def test_bad_scheme_refused(self):
        with self.assertRaises(SystemExit):
            openai_agent.resolve_endpoint("file:///etc/passwd", "auto")


class ToolSandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "AGENT_BRIEF.md").write_text("brief", encoding="utf-8")
        (self.tmp / "briefs").mkdir()
        (self.tmp / "briefs/improve.md").write_text("improve", encoding="utf-8")
        (self.tmp / "results/anna").mkdir(parents=True)
        (self.tmp / "results/anna/01.png").write_bytes(PNG_1X1)
        (self.tmp / ".git").mkdir()
        (self.tmp / ".git/config").write_text("secret-token", encoding="utf-8")
        self.runner = openai_agent.ToolRunner(ALLOWED, self.tmp, {
            **os.environ, "LLM_API_KEY": "sk-secret", "OPENAI_API_KEY": "sk-oa", "MY_SECRET": "nope",
        })

    def test_blocks_path_escapes_symlinks_and_secrets(self):
        self.assertNotIn("LLM_API_KEY", self.runner.env)
        self.assertNotIn("OPENAI_API_KEY", self.runner.env)
        self.assertNotIn("MY_SECRET", self.runner.env)

        for p in (".git/config", "../outside", "/etc/passwd", "scripts/llm_env.sh"):
            text, img = self.runner.run_tool("Read", {"file_path": p})
            self.assertTrue(text.startswith("Error:"), (p, text))
            self.assertIsNone(img)

        for p in ("AGENT_BRIEF.md", "../evil.txt", "scripts/evil.py"):
            text, _ = self.runner.run_tool("Write", {"file_path": p, "content": "x"})
            self.assertTrue(text.startswith("Error:"), (p, text))

        link = self.tmp / "results/anna/link"
        link.symlink_to(self.tmp / ".git/config")
        text, _ = self.runner.run_tool("Read", {"file_path": "results/anna/link"})
        self.assertIn("symlink", text)

    def test_blocks_unsafe_commands_and_allows_brief_commands(self):
        bad_cmds = [
            "cat .git/config",
            "printenv",
            "adb push /tmp/a /sdcard/b",
            "adb -H 1.2.3.4 devices",
            "adb shell echo hi; cat .git/config",
            "ls /etc",
            "mkdir /tmp/evil",
            "python3 results/anna/evil.py",
            "sleep 999",
        ]
        for cmd in bad_cmds:
            text, _ = self.runner.run_tool("Bash", {"command": cmd})
            self.assertTrue(text.startswith("Error:"), (cmd, text))

        ok_text, _ = self.runner.run_tool("Bash", {"command": "ls results/anna"})
        self.assertIn("exit_code=0", ok_text)
        self.assertIn("01.png", ok_text)

    def test_read_write_edit_and_png_attachment(self):
        txt, img = self.runner.run_tool("Read", {"file_path": "results/anna/01.png"})
        self.assertIn("attached below", txt)
        self.assertTrue(img.startswith("data:image/png;base64,"))

        w, _ = self.runner.run_tool("Write", {"file_path": "results/anna/report.md", "content": "hello bug"})
        self.assertIn("Wrote results/anna/report.md", w)
        e, _ = self.runner.run_tool("Edit", {"file_path": "results/anna/report.md",
                                              "old_string": "bug", "new_string": "issue"})
        self.assertIn("Edited results/anna/report.md", e)
        self.assertEqual((self.tmp / "results/anna/report.md").read_text(), "hello issue")


class OpenAIAgentEndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.work = self.tmp / "work"
        (self.work / "results/anna").mkdir(parents=True)
        (self.work / "AGENT_BRIEF.md").write_text("Test brief", encoding="utf-8")
        (self.work / "SYSTEM_PROMPT.md").write_text("System QA prompt", encoding="utf-8")
        (self.work / "results/anna/01.png").write_bytes(PNG_1X1)

    def run_cli(self, model, base_url, wire_api="auto", max_turns=20, **env):
        clean = {k: v for k, v in os.environ.items()
                 if not k.startswith(("OPENAI_", "CODEX_", "ANTHROPIC_", "CLAUDE_", "LLM_", "GITHUB_"))}
        full = {**clean, **env}
        events = self.tmp / "events.jsonl"
        cmd = [sys.executable, str(ROOT / "scripts/openai_agent.py"),
               "--model", model, "--allowed", ALLOWED, "--prompt", "Run test",
               "--system-prompt-file", str(self.work / "SYSTEM_PROMPT.md"),
               "--max-turns", str(max_turns), "--events", str(events), "--wire-api", wire_api]
        if base_url:
            cmd += ["--base-url", base_url]
        return subprocess.run(cmd, cwd=self.work, env=full, capture_output=True, text=True, timeout=30), events

    def test_chat_completions_reads_screenshot_and_writes_report(self):
        def handler(path, body, step):
            self.assertEqual(path, "/v1/chat/completions")
            if step == 1:
                return 200, {
                    "choices": [{"message": {"role": "assistant", "content": "", "tool_calls": [
                        {"id": "c1", "type": "function",
                         "function": {"name": "Read", "arguments": '{"file_path":"results/anna/01.png"}'}}
                    ]}}],
                    "usage": {"prompt_tokens": 100, "prompt_tokens_details": {"cached_tokens": 40}, "completion_tokens": 10},
                }
            if step == 2:
                # Image must arrive in a user message after the tool output, not inside role=tool
                self.assertEqual(body["messages"][-2]["role"], "tool")
                self.assertEqual(body["messages"][-1]["role"], "user")
                self.assertEqual(body["messages"][-1]["content"][1]["type"], "image_url")
                return 200, {
                    "choices": [{"message": {"role": "assistant", "content": "", "tool_calls": [
                        {"id": "c2", "type": "function",
                         "function": {"name": "Write",
                                      "arguments": '{"file_path":"results/anna/report.md","content":"# Bug"}'}}
                    ]}}],
                    "usage": {"prompt_tokens": 200, "completion_tokens": 20},
                }
            return 200, {
                "choices": [{"message": {"role": "assistant", "content": "Tested, found 1 bug."}}],
                "usage": {"prompt_tokens": 50, "completion_tokens": 5},
            }

        srv = _MockServer(handler)
        try:
            proc, events = self.run_cli("qwen2.5-vl-72b", srv.base_url, LLM_API_KEY="sk-qwen")
        finally:
            srv.close()

        self.assertEqual(proc.returncode, 0, proc.stderr)
        res = json.loads(proc.stdout)
        self.assertEqual((res["agent"], res["subtype"], res["is_error"], res["num_turns"]),
                         ("openai", "success", False, 2))
        self.assertEqual(res["usage"], {"input_tokens": 310, "cache_read_input_tokens": 40, "output_tokens": 35})
        self.assertEqual((self.work / "results/anna/report.md").read_text(), "# Bug")
        self.assertEqual(srv.requests[0]["auth"], "Bearer sk-qwen")
        self.assertEqual(srv.requests[0]["ua"], "OpenAI/Python 1.0")
        self.assertTrue(events.exists())

        out_file = self.tmp / "agent-output.json"
        out_file.write_text(proc.stdout)
        self.assertEqual(agent_status.classify(out_file, self.tmp / "none.txt"), ("finished", {"num_turns": 2}))
        self.assertEqual(ecr_trace.model_of(out_file), "qwen2.5-vl-72b")
        self.assertEqual(map_stats.run_cost(out_file)["num_turns"], 2)

    def test_responses_api_and_local_no_key(self):
        def handler(path, body, step):
            self.assertEqual(path, "/v1/responses")
            if step == 1:
                return 200, {
                    "output": [
                        {"type": "function_call", "call_id": "fc_1", "name": "Read",
                         "arguments": '{"file_path":"results/anna/01.png"}'}
                    ],
                    "usage": {"input_tokens": 80, "input_tokens_details": {"cached_tokens": 20}, "output_tokens": 12},
                }
            if step == 2:
                self.assertEqual(body["input"][-2]["type"], "function_call_output")
                self.assertEqual(body["input"][-1]["role"], "user")
                self.assertEqual(body["input"][-1]["content"][1]["type"], "input_image")
                return 200, {
                    "output": [{"type": "message", "role": "assistant",
                                "content": [{"type": "output_text", "text": "Done via responses."}]}],
                    "usage": {"input_tokens": 90, "output_tokens": 8},
                }
            raise AssertionError("unexpected step")

        srv = _MockServer(handler)
        try:
            proc, _ = self.run_cli("gpt-5.4", srv.base_url + "/responses")
        finally:
            srv.close()

        self.assertEqual(proc.returncode, 0, proc.stderr)
        res = json.loads(proc.stdout)
        self.assertEqual((res["subtype"], res["num_turns"], res["result"]), ("success", 1, "Done via responses."))
        self.assertIsNone(srv.requests[0]["auth"])   # local server without API key works

    def test_http_errors_classify_with_agent_status(self):
        for code, msg, expected in (
            (401, "Invalid API key", "auth"),
            (402, "insufficient_quota", "credit"),
        ):
            srv = _MockServer(lambda p, b, s, c=code, m=msg: (c, {"error": {"message": m}}))
            try:
                proc, _ = self.run_cli("gpt-4o", srv.base_url, LLM_API_KEY="bad")
            finally:
                srv.close()
            self.assertNotEqual(proc.returncode, 0)
            out_file = self.tmp / "out.json"
            out_file.write_text(proc.stdout)
            self.assertEqual(agent_status.classify(out_file, self.tmp / "none.txt")[0], expected)


class EnvAndWiring(unittest.TestCase):
    def test_llm_env_routes_openai_prefixes(self):
        clean = {k: v for k, v in os.environ.items()
                 if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_", "LLM_", "OPENAI_", "CODEX_", "AGENT_"))
                 and k != "MODEL"}
        for model, url, wire, name in (
            ("openai:gpt-4o", "https://relay.example/v1", "auto", "gpt-4o"),
            ("openai:qwen2.5-vl", "http://127.0.0.1:8000", "auto", "qwen2.5-vl"),
            ("openai-responses:gpt-5.4", "https://relay.example/v1", "responses", "gpt-5.4"),
        ):
            script = (f'source "{ROOT / "scripts/llm_env.sh"}" || exit 3; '
                      'echo "$AGENT_CLI|$OPENAI_MODEL|$OPENAI_WIRE_API"')
            out = subprocess.run(["bash", "-c", script],
                                 env={**clean, "MODEL": model, "LLM_BASE_URL": url},
                                 capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            self.assertEqual(out.stdout.strip().splitlines()[-1], f"openai|{name}|{wire}")

    def test_all_platforms_wire_openai_agent(self):
        for rel in ("scripts/android/run_agent.sh", "scripts/ios/run_agent.sh", "scripts/web/run_agent.sh"):
            text = (ROOT / rel).read_text(encoding="utf-8")
            self.assertIn("scripts/openai_agent.py", text, rel)

    def test_repair_refuses_openai_prefix(self):
        import repair
        proposal, cost = repair.ask_agent("p", {"MODEL": "openai:gpt-4o"}, lambda *a: (0, ""), Path(tempfile.mkdtemp()))
        self.assertIsNone(proposal)
        self.assertIn("Claude model", cost["error"])


if __name__ == "__main__":
    unittest.main()
