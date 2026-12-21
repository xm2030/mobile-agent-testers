"""scripts/android/type.py: offline shell-quoting and multiline safety tests."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "android" / "type.py"

# Stand-in for `adb` that mimics Android's `adb shell`: it joins all arguments after
# `shell` into a single string and runs it with `/bin/sh -c`, with a fake `input`
# command on PATH that records its exact argv as JSON lines.
FAKE_ADB = """#!/bin/sh
if [ "$1" = "shell" ]; then
  shift
  cmd="$*"
  PATH="$FAKE_DEVICE_BIN:$PATH" /bin/sh -c "$cmd"
  exit $?
fi
echo "unexpected adb call: $*" >&2
exit 1
"""


def _write_lf(path, text):
    # Path.write_text(newline=) needs Python 3.10; CI also runs 3.9.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


class AndroidType(unittest.TestCase):
    def run_type(self, text, action_log=None):
        work = Path(tempfile.mkdtemp())
        host_bin = work / "host_bin"
        device_bin = work / "device_bin"
        host_bin.mkdir()
        device_bin.mkdir()
        _write_lf(host_bin / "adb", FAKE_ADB)
        (host_bin / "adb").chmod(0o755)
        fake_input = (
            f"#!{sys.executable}\n"
            "import json, os, sys\n"
            "with open(os.environ['FAKE_INPUT_LOG'], 'a', encoding='utf-8') as f:\n"
            "    f.write(json.dumps(sys.argv[1:]) + '\\n')\n"
        )
        _write_lf(device_bin / "input", fake_input)
        (device_bin / "input").chmod(0o755)
        input_log = work / "input.log"
        input_log.write_text("", encoding="utf-8")
        marker = work / "pwned"
        env = {
            "PATH": f"{host_bin}:{os.environ.get('PATH', '')}",
            "FAKE_DEVICE_BIN": str(device_bin),
            "FAKE_INPUT_LOG": str(input_log),
            "HOME": str(work),
        }
        if action_log is not None:
            env["ECR_ACTION_LOG"] = str(action_log)
        proc = subprocess.run(
            [sys.executable, str(SCRIPT), text.replace("__MARKER__", str(marker))],
            cwd=work,
            capture_output=True,
            text=True,
            env=env,
        )
        calls = [
            json.loads(line)
            for line in input_log.read_text(encoding="utf-8").splitlines()
            if line.strip()
        ]
        return proc, calls, marker

    def test_newline_and_carriage_return_cannot_execute_shell_commands(self):
        for sep in ("\n", "\r", "\r\n"):
            with self.subTest(sep=repr(sep)):
                proc, calls, marker = self.run_type(f"hello{sep}touch\t__MARKER__")
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertFalse(marker.exists(), f"shell command executed via {sep!r}")
                text_calls = [c for c in calls if c[:1] == ["text"]]
                enter_calls = [c for c in calls if c == ["keyevent", "KEYCODE_ENTER"]]
                self.assertEqual(text_calls, [["text", "hello"], ["text", f"touch%s{marker}"]])
                self.assertEqual(len(enter_calls), 1)

    def test_shell_metacharacters_globs_and_tabs_stay_literal(self):
        payload = "a;touch __MARKER__ $(touch __MARKER__) `touch __MARKER__` 'q' \"d\" \\ [a-z] ? * ! ~ # $HOME\tbar"
        proc, calls, marker = self.run_type(payload)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertFalse(marker.exists(), "shell metacharacter payload executed a command")
        text_calls = [c for c in calls if c[:1] == ["text"]]
        expected = payload.replace("__MARKER__", str(marker)).replace("\t", " ").replace(" ", "%s")
        self.assertEqual(text_calls, [["text", expected]])

    def test_accents_stripped_and_empty_string_only_clears_field(self):
        action_log = Path(tempfile.mkdtemp()) / "actions.tsv"
        proc, calls, _ = self.run_type("caf\u00e9 ok", action_log=action_log)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        text_calls = [c for c in calls if c[:1] == ["text"]]
        self.assertEqual(text_calls, [["text", "cafe%sok"]])
        self.assertEqual(action_log.read_text(encoding="utf-8"), "0\ttype\tcafe ok\n")

        proc2, calls2, _ = self.run_type("")
        self.assertEqual(proc2.returncode, 0, proc2.stderr)
        self.assertEqual([c for c in calls2 if c[:1] == ["text"]], [])


if __name__ == "__main__":
    unittest.main()
