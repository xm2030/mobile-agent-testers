"""Runs a tester against any OpenAI-compatible API (`/v1/chat/completions` or `/v1/responses`).

Usage: python3 scripts/openai_agent.py --model MODEL --prompt TEXT --allowed "$ALLOWED"
           [--max-turns 400] [--system-prompt-file SYSTEM_PROMPT.md] [--events results/agent-events.jsonl]
           [--base-url URL] [--wire-api auto|chat|responses]

Designed for GPT models and local/self-hosted open-source vision models (e.g. Qwen on vLLM,
Ollama, SGLang, LM Studio, or API relays) speaking either `/v1/chat/completions` or `/v1/responses`.

Security boundaries mirror scripts/codex_agent.py and scripts/opencode_agent.py:
- Only commands matching the `--allowed` `Bash(...)` grants execute, directly with `shell=False`
  (no shell expansion or arbitrary chaining); `adb` is scoped to phone actions, and `ls`/`mkdir`
  paths stay inside the allowed Read/Write folders.
- `Read` opens only files matching `Read(...)`/`Write(...)` grants; images are base64-attached so
  multimodal models inspect screenshots directly, with older screenshots pruned to bound context.
- `Write`/`Edit` write only under `Write(...)`/`Edit(...)` folders (`results/`).
- Child commands receive no variable matching `NOT_FOR_COMMANDS` or secret keys.
"""
import argparse
import base64
import fnmatch
import json
import os
import re
import shlex
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from codex_agent import NOT_FOR_COMMANDS, grants  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BASE_URL = "https://api.openai.com/v1"
SAFE_ADB = ("shell", "exec-out", "logcat", "devices")
IMAGE_MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
              ".webp": "image/webp", ".gif": "image/gif"}
MAX_IMAGE_BYTES = 10 * 1024 * 1024
MAX_TEXT_CHARS = 200_000
MAX_BASH_CHARS = 24_000
MAX_INLINE_IMAGES = 6
HTTP_TIMEOUT_S = 180
MAX_HTTP_RETRIES = 2

TOOL_SPECS = [
    ("Bash", "Run one allowed phone or helper command from the brief (no shell chaining).",
     {"type": "object", "properties": {"command": {"type": "string", "description": "Exact command to run"}},
      "required": ["command"], "additionalProperties": False}),
    ("Read", "Read a brief file, personas.json, bug_report.md, or a screenshot/file under results/.",
     {"type": "object", "properties": {"file_path": {"type": "string", "description": "Path relative to repo root"}},
      "required": ["file_path"], "additionalProperties": False}),
    ("Write", "Write a file under results/<persona>/ (e.g. report.md or findings.json).",
     {"type": "object",
      "properties": {"file_path": {"type": "string", "description": "Path under results/"},
                     "content": {"type": "string", "description": "Full file content"}},
      "required": ["file_path", "content"], "additionalProperties": False}),
    ("Edit", "Replace text in an existing file under results/<persona>/.",
     {"type": "object",
      "properties": {"file_path": {"type": "string", "description": "Path under results/"},
                     "old_string": {"type": "string", "description": "Exact text to replace"},
                     "new_string": {"type": "string", "description": "Replacement text"},
                     "replace_all": {"type": "boolean", "description": "Replace every occurrence"}},
      "required": ["file_path", "old_string", "new_string"], "additionalProperties": False}),
]


def resolve_endpoint(base_url, wire_api="auto"):
    """Returns (wire_api, full_endpoint_url) for `chat` (/chat/completions) or `responses` (/responses)."""
    raw = (base_url or "").strip().rstrip("/") or DEFAULT_BASE_URL
    parts = urlsplit(raw)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        raise SystemExit("openai_agent: llm_base_url must be an http:// or https:// URL")
    path = parts.path.rstrip("/")
    mode = (wire_api or "auto").strip().lower()
    if mode not in ("auto", "chat", "responses"):
        raise SystemExit(f"openai_agent: unsupported wire_api '{wire_api}' (expected auto, chat, or responses)")
    if mode == "auto":
        if path.endswith("/responses"):
            mode = "responses"
            path = path[:-len("/responses")].rstrip("/")
        elif path.endswith("/chat/completions"):
            mode = "chat"
            path = path[:-len("/chat/completions")].rstrip("/")
        else:
            mode = "chat"
    else:
        for suffix in ("/responses", "/chat/completions"):
            if path.endswith(suffix):
                path = path[:-len(suffix)].rstrip("/")
                break
    if not path:
        path = "/v1"
    endpoint = f"{path}/responses" if mode == "responses" else f"{path}/chat/completions"
    return mode, urlunsplit((parts.scheme, parts.netloc, endpoint, parts.query, ""))


def chat_tools():
    return [{"type": "function", "function": {"name": n, "description": d, "parameters": p}}
            for n, d, p in TOOL_SPECS]


def responses_tools():
    return [{"type": "function", "name": n, "description": d, "parameters": p}
            for n, d, p in TOOL_SPECS]


def _has_symlink_inside(root, target):
    """True if any path component from `root` down to `target` (that exists) is a symlink."""
    try:
        rel = target.relative_to(root)
    except ValueError:
        return True
    cur = root
    for part in rel.parts:
        cur = cur / part
        if cur.is_symlink():
            return True
    return False


def _match_prefix(rel_posix, prefixes):
    return any(rel_posix == p or rel_posix.startswith(p + "/") for p in prefixes)


class ToolRunner:
    """Executes `Bash`, `Read`, `Write`, `Edit` within `--allowed` grants."""

    def __init__(self, allowed, root, env):
        self.root = Path(root).resolve()
        self.commands, self.reads, self.writes = grants(allowed, self.root, skip=set(), who="openai_agent")
        if not self.writes:
            raise SystemExit("openai_agent: no Write() grant in --allowed: the agent could not write its report")
        for w in self.writes:
            (self.root / w).mkdir(parents=True, exist_ok=True)
        self.read_prefixes = self.reads + self.writes
        self.env = {k: v for k, v in env.items()
                    if not any(fnmatch.fnmatchcase(k.upper(), p) for p in NOT_FOR_COMMANDS)}

    def _safe_path(self, raw_path, prefixes, must_exist=False):
        if not isinstance(raw_path, str) or not raw_path.strip() or "\x00" in raw_path:
            raise ValueError("empty or invalid path")
        candidate = Path(raw_path)
        joined = candidate if candidate.is_absolute() else (self.root / candidate)
        if _has_symlink_inside(self.root, joined):
            raise ValueError(f"path uses a symlink or escapes repository: {raw_path}")
        resolved = joined.resolve()
        try:
            rel = resolved.relative_to(self.root).as_posix()
        except ValueError:
            raise ValueError(f"path escapes repository: {raw_path}")
        if not _match_prefix(rel, prefixes):
            raise ValueError(f"path is outside allowed scope: {raw_path}")
        if must_exist and not resolved.exists():
            raise ValueError(f"file not found: {raw_path}")
        return resolved, rel

    def _parse_bash(self, command):
        if not isinstance(command, str) or not command.strip():
            raise ValueError("empty command")
        try:
            tokens = shlex.split(command)
        except ValueError as exc:
            raise ValueError(f"invalid command syntax: {exc}") from exc
        if not tokens:
            raise ValueError("empty command")
        tail_n = None
        if "|" in tokens:
            pipe_idx = tokens.index("|")
            left, right = tokens[:pipe_idx], tokens[pipe_idx + 1:]
            if "|" in right or not left or left[0] != "adb" or len(left) < 2 or left[1] != "logcat":
                raise ValueError("pipes are refused except `adb logcat ... | tail -N`")
            if len(right) == 2 and right[0] == "tail" and re.fullmatch(r"-\d+", right[1]):
                tail_n = int(right[1][1:])
            elif len(right) == 3 and right[0] == "tail" and right[1] == "-n" and right[2].isdigit():
                tail_n = int(right[2])
            else:
                raise ValueError("pipes are refused except `adb logcat ... | tail -N`")
            tokens = left
        matched = self._match_command(tokens)
        if not matched:
            raise ValueError(f"command is not in the brief's allowed list: {tokens[0]}")
        is_type = len(matched) >= 2 and Path(matched[1]).name == "type.py"
        if not is_type and any(op in tok for tok in tokens for op in (";", "&&", "||", "$(", "`", ">", "<")):
            raise ValueError("shell chaining and redirections are refused")
        return matched, tail_n

    def _match_command(self, tokens):
        head = tokens[0]
        if head in ("python3", "bash") and len(tokens) >= 2:
            script_cand = Path(tokens[1])
            script_joined = script_cand if script_cand.is_absolute() else (self.root / script_cand)
            if not _has_symlink_inside(self.root, script_joined):
                resolved_script = str(script_joined.resolve())
                cand = [head, resolved_script] + tokens[2:]
                if any(cand[:len(p)] == p for p in self.commands):
                    return cand
        if not any(tokens[:len(p)] == p for p in self.commands):
            return None
        if head == "adb":
            if len(tokens) < 2 or tokens[1] not in SAFE_ADB:
                raise ValueError("adb is allowed only for shell, exec-out, logcat, or devices")
        elif head == "sleep":
            if len(tokens) != 2:
                raise ValueError("sleep takes one duration in seconds")
            try:
                secs = float(tokens[1])
            except ValueError as exc:
                raise ValueError("sleep duration must be a number") from exc
            if secs < 0 or secs > 120:
                raise ValueError("sleep duration must be between 0 and 120 seconds")
        elif head == "ls":
            paths = [t for t in tokens[1:] if not t.startswith("-")]
            if not paths:
                tokens = tokens + [self.writes[0]]
            else:
                for p in paths:
                    self._safe_path(p, self.read_prefixes)
        elif head == "mkdir":
            paths = [t for t in tokens[1:] if not t.startswith("-")]
            if not paths:
                raise ValueError("mkdir requires a path under results/")
            for p in paths:
                self._safe_path(p, self.writes)
        return tokens

    def run_tool(self, name, args):
        """Returns (text_result, optional_image_data_url)."""
        try:
            args = args if isinstance(args, dict) else {}
            if name == "Bash":
                argv, tail_n = self._parse_bash(args.get("command"))
                proc = subprocess.run(argv, cwd=self.root, env=self.env, stdin=subprocess.DEVNULL,
                                      capture_output=True, text=True, errors="replace", timeout=120)
                out = proc.stdout or ""
                if tail_n is not None:
                    out = "\n".join(out.splitlines()[-tail_n:]) + ("\n" if out.endswith("\n") else "")
                combined = out + (f"\n[stderr]\n{proc.stderr}" if proc.stderr else "")
                if len(combined) > MAX_BASH_CHARS:
                    combined = combined[:MAX_BASH_CHARS] + "\n...[truncated]"
                return f"exit_code={proc.returncode}\n{combined.strip()}", None

            if name == "Read":
                path, rel = self._safe_path(args.get("file_path") or args.get("path"),
                                            self.read_prefixes, must_exist=True)
                if path.is_dir():
                    entries = sorted(p.name + ("/" if p.is_dir() else "") for p in path.iterdir())
                    return f"Directory {rel}:\n" + "\n".join(entries), None
                mime = IMAGE_MIME.get(path.suffix.lower())
                if mime:
                    raw = path.read_bytes()
                    if len(raw) > MAX_IMAGE_BYTES:
                        return f"Error: image {rel} exceeds {MAX_IMAGE_BYTES} bytes", None
                    b64 = base64.b64encode(raw).decode("ascii")
                    return f"Image {rel} ({len(raw)} bytes) attached below.", f"data:{mime};base64,{b64}"
                text = path.read_text(encoding="utf-8", errors="replace")
                if len(text) > MAX_TEXT_CHARS:
                    text = text[:MAX_TEXT_CHARS] + "\n...[truncated]"
                return text, None

            if name == "Write":
                path, rel = self._safe_path(args.get("file_path") or args.get("path"), self.writes)
                content = args.get("content")
                if not isinstance(content, str):
                    return "Error: content must be a string", None
                path.parent.mkdir(parents=True, exist_ok=True)
                if path.is_symlink():
                    return f"Error: refusing symlink target: {rel}", None
                path.write_text(content, encoding="utf-8")
                return f"Wrote {rel} ({len(content)} chars)", None

            if name == "Edit":
                path, rel = self._safe_path(args.get("file_path") or args.get("path"),
                                            self.writes, must_exist=True)
                old = args.get("old_string")
                new = args.get("new_string")
                if not isinstance(old, str) or not isinstance(new, str) or not old:
                    return "Error: old_string and new_string must be non-empty/string", None
                text = path.read_text(encoding="utf-8", errors="replace")
                count = text.count(old)
                if count == 0:
                    return f"Error: old_string not found in {rel}", None
                if count > 1 and not args.get("replace_all"):
                    return f"Error: old_string matched {count} times in {rel}; set replace_all=true or give more context", None
                updated = text.replace(old, new) if args.get("replace_all") else text.replace(old, new, 1)
                path.write_text(updated, encoding="utf-8")
                return f"Edited {rel} ({count if args.get('replace_all') else 1} replacement)", None

            return f"Error: unknown tool '{name}'", None
        except Exception as exc:
            return f"Error: {exc}", None


def _post_json(url, key, payload):
    body = json.dumps(payload).encode("utf-8")
    headers = {"Content-Type": "application/json", "Accept": "application/json", "User-Agent": "OpenAI/Python 1.0"}
    if key:
        headers["Authorization"] = f"Bearer {key}"
    for attempt in range(MAX_HTTP_RETRIES + 1):
        req = urllib.request.Request(url, data=body, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT_S) as resp:
                return json.loads(resp.read().decode("utf-8", errors="replace"))
        except urllib.error.HTTPError as err:
            raw = err.read().decode("utf-8", errors="replace")
            if err.code in (429, 502, 503, 504) and attempt < MAX_HTTP_RETRIES:
                time.sleep(2 ** attempt)
                continue
            detail = raw[:1000]
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, dict) and isinstance(parsed.get("error"), dict):
                    detail = parsed["error"].get("message") or detail
            except ValueError:
                pass
            raise RuntimeError(f"HTTP {err.code}: {detail}") from err
        except (urllib.error.URLError, TimeoutError, OSError) as err:
            if attempt < MAX_HTTP_RETRIES:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f"request failed: {err}") from err


def _prune_images_chat(messages, keep=MAX_INLINE_IMAGES):
    """Keeps only the most recent `keep` image_url blocks in Chat Completions messages."""
    positions = []
    for mi, m in enumerate(messages):
        content = m.get("content")
        if isinstance(content, list):
            for pi, part in enumerate(content):
                if isinstance(part, dict) and part.get("type") == "image_url":
                    positions.append((mi, pi))
    for mi, pi in positions[:-keep] if len(positions) > keep else ():
        messages[mi]["content"][pi] = {"type": "text", "text": "[earlier screenshot omitted]"}


def _prune_images_responses(items, keep=MAX_INLINE_IMAGES):
    """Keeps only the most recent `keep` input_image blocks in Responses API input items."""
    positions = []
    for ii, item in enumerate(items):
        content = item.get("content")
        if isinstance(content, list):
            for pi, part in enumerate(content):
                if isinstance(part, dict) and part.get("type") == "input_image":
                    positions.append((ii, pi))
    for ii, pi in positions[:-keep] if len(positions) > keep else ():
        items[ii]["content"][pi] = {"type": "input_text", "text": "[earlier screenshot omitted]"}


def _add_chat_usage(usage, resp_usage):
    if not isinstance(resp_usage, dict):
        return
    pt = resp_usage.get("prompt_tokens")
    ct = resp_usage.get("completion_tokens")
    cached = (resp_usage.get("prompt_tokens_details") or {}).get("cached_tokens")
    if isinstance(cached, int) and not isinstance(cached, bool):
        usage["cache_read_input_tokens"] += cached
    if isinstance(pt, int) and not isinstance(pt, bool):
        uncached = max(pt - (cached if isinstance(cached, int) else 0), 0)
        usage["input_tokens"] += uncached
    if isinstance(ct, int) and not isinstance(ct, bool):
        usage["output_tokens"] += ct


def _add_responses_usage(usage, resp_usage):
    if not isinstance(resp_usage, dict):
        return
    it = resp_usage.get("input_tokens")
    ot = resp_usage.get("output_tokens")
    cached = (resp_usage.get("input_tokens_details") or {}).get("cached_tokens")
    if isinstance(cached, int) and not isinstance(cached, bool):
        usage["cache_read_input_tokens"] += cached
    if isinstance(it, int) and not isinstance(it, bool):
        uncached = max(it - (cached if isinstance(cached, int) else 0), 0)
        usage["input_tokens"] += uncached
    if isinstance(ot, int) and not isinstance(ot, bool):
        usage["output_tokens"] += ot


def _parse_tool_args(raw):
    if isinstance(raw, dict):
        return raw
    if not isinstance(raw, str) or not raw.strip():
        return {}
    try:
        val = json.loads(raw)
        return val if isinstance(val, dict) else {}
    except ValueError:
        return {}


def _emit(events_file, obj):
    if events_file:
        events_file.write(json.dumps(obj, ensure_ascii=False) + "\n")
        events_file.flush()


def _run_chat_loop(endpoint, key, model, system_prompt, prompt, runner, max_turns, events_file):
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})
    tools = chat_tools()
    usage = {"input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 0}
    turns, last_text = 0, ""

    while True:
        _prune_images_chat(messages)
        resp = _post_json(endpoint, key, {"model": model, "messages": messages, "tools": tools})
        _emit(events_file, {"type": "chat.response", "response": resp})
        _add_chat_usage(usage, resp.get("usage"))
        choices = resp.get("choices") or []
        if not choices or not isinstance(choices[0], dict):
            raise RuntimeError("empty choices in /chat/completions response")
        msg = choices[0].get("message") or {}
        if isinstance(msg.get("content"), str) and msg["content"].strip():
            last_text = msg["content"]
        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            return "success", turns, last_text, usage

        assistant_msg = {"role": "assistant", "content": msg.get("content") or "", "tool_calls": tool_calls}
        messages.append(assistant_msg)
        images = []
        for tc in tool_calls:
            if max_turns and turns >= max_turns:
                return "error_max_turns", turns, last_text, usage
            fn = tc.get("function") or {}
            name = fn.get("name", "")
            args = _parse_tool_args(fn.get("arguments"))
            text_out, img_url = runner.run_tool(name, args)
            turns += 1
            _emit(events_file, {"type": "tool_result", "name": name, "ok": not text_out.startswith("Error:")})
            messages.append({"role": "tool", "tool_call_id": tc.get("id") or f"call_{turns}", "content": text_out})
            if img_url:
                images.append({"type": "image_url", "image_url": {"url": img_url}})
        if images:
            messages.append({"role": "user",
                             "content": [{"type": "text", "text": "Screenshot(s) from Read:"}] + images})
        if max_turns and turns >= max_turns:
            return "error_max_turns", turns, last_text, usage


def _extract_response_text(item):
    parts = item.get("content")
    if isinstance(parts, str):
        return parts
    if not isinstance(parts, list):
        return ""
    texts = [p.get("text", "") for p in parts
             if isinstance(p, dict) and p.get("type") in ("output_text", "text") and isinstance(p.get("text"), str)]
    return "\n".join(t for t in texts if t)


def _run_responses_loop(endpoint, key, model, system_prompt, prompt, runner, max_turns, events_file):
    items = [{"role": "user", "content": prompt}]
    tools = responses_tools()
    usage = {"input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 0}
    turns, last_text = 0, ""

    while True:
        _prune_images_responses(items)
        payload = {"model": model, "input": items, "tools": tools}
        if system_prompt:
            payload["instructions"] = system_prompt
        resp = _post_json(endpoint, key, payload)
        _emit(events_file, {"type": "responses.response", "response": resp})
        _add_responses_usage(usage, resp.get("usage"))
        if isinstance(resp.get("error"), dict) and resp["error"].get("message"):
            raise RuntimeError(resp["error"]["message"])
        output_items = resp.get("output") or []
        if not isinstance(output_items, list):
            raise RuntimeError("invalid output in /responses response")

        calls = []
        for item in output_items:
            if not isinstance(item, dict):
                continue
            kind = item.get("type")
            if kind == "message":
                txt = _extract_response_text(item)
                if txt.strip():
                    last_text = txt
                items.append({"role": item.get("role") or "assistant", "content": item.get("content") or txt})
            elif kind == "function_call":
                calls.append(item)
                items.append({"type": "function_call", "call_id": item.get("call_id"),
                              "name": item.get("name"), "arguments": item.get("arguments") or "{}"})
        if not calls:
            return "success", turns, last_text, usage

        images = []
        for call in calls:
            if max_turns and turns >= max_turns:
                return "error_max_turns", turns, last_text, usage
            name = call.get("name", "")
            args = _parse_tool_args(call.get("arguments"))
            text_out, img_url = runner.run_tool(name, args)
            turns += 1
            _emit(events_file, {"type": "tool_result", "name": name, "ok": not text_out.startswith("Error:")})
            items.append({"type": "function_call_output", "call_id": call.get("call_id") or f"call_{turns}",
                          "output": text_out})
            if img_url:
                images.append({"type": "input_image", "image_url": img_url})
        if images:
            items.append({"role": "user",
                          "content": [{"type": "input_text", "text": "Screenshot(s) from Read:"}] + images})
        if max_turns and turns >= max_turns:
            return "error_max_turns", turns, last_text, usage


def run(args, out=sys.stdout):
    raw_base = (args.base_url or os.environ.get("LLM_BASE_URL") or "").strip()
    wire, endpoint = resolve_endpoint(raw_base, args.wire_api)
    key = os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
    if not raw_base and not key:
        raise SystemExit("openai_agent: no key: set OPENAI_API_KEY or LLM_API_KEY")

    root = Path.cwd().resolve()
    runner = ToolRunner(args.allowed, root, os.environ)
    system = Path(args.system_prompt_file).read_text(encoding="utf-8").strip() if args.system_prompt_file else ""
    note = f"Working directory is {root}. Use repo-relative paths (e.g. AGENT_BRIEF.md, results/<persona>/)."
    system_prompt = (system + "\n\n" + note).strip()

    events_file = open(args.events, "w", encoding="utf-8") if args.events else None
    start = time.time()
    subtype, turns, text, usage = "error", 0, "", {"input_tokens": 0, "cache_read_input_tokens": 0, "output_tokens": 0}
    try:
        loop = _run_responses_loop if wire == "responses" else _run_chat_loop
        subtype, turns, text, usage = loop(endpoint, key, args.model, system_prompt, args.prompt,
                                           runner, args.max_turns, events_file)
    except Exception as exc:
        subtype = "error"
        text = str(exc)
        sys.stderr.write(f"openai_agent: {text}\n")
    finally:
        if events_file:
            events_file.close()

    result = {
        "type": "result",
        "agent": "openai",
        "subtype": subtype,
        "is_error": subtype != "success",
        "num_turns": turns,
        "duration_ms": int((time.time() - start) * 1000),
        "result": text,
        "usage": usage,
        "modelUsage": {
            args.model: {
                "inputTokens": usage["input_tokens"],
                "outputTokens": usage["output_tokens"],
                "cacheReadInputTokens": usage["cache_read_input_tokens"],
            }
        },
    }
    out.write(json.dumps(result) + "\n")
    return result


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--model", required=True, help="OpenAI or compatible model name (e.g. gpt-4o, qwen2.5-vl)")
    ap.add_argument("--prompt", required=True)
    ap.add_argument("--allowed", required=True, help="the Claude Code --allowedTools string of the run")
    ap.add_argument("--max-turns", type=int, default=400)
    ap.add_argument("--system-prompt-file", default=str(ROOT / "SYSTEM_PROMPT.md"))
    ap.add_argument("--events", help="where API/tool events go (JSONL)")
    ap.add_argument("--base-url", default="", help="custom OpenAI-compatible base URL")
    ap.add_argument("--wire-api", default="auto", choices=("auto", "chat", "responses"),
                    help="auto (/chat/completions unless URL ends with /responses), chat, or responses")
    result = run(ap.parse_args(argv))
    return 0 if result["subtype"] == "success" else 1


if __name__ == "__main__":
    sys.exit(main())
