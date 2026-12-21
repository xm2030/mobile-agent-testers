"""SYSTEM_PROMPT.md: the short system prompt every agent is started with (issue #43).

Claude Code's own system prompt is written for coding work and is sent again on
every turn; this file replaces it, so it must stay short and still carry what
the agent needs (the brief holds the mission).
"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROMPT = ROOT / "SYSTEM_PROMPT.md"
AGENTS = ("scripts/android/run_agent.sh", "scripts/ios/run_agent.sh", "scripts/web/run_agent.sh")


class SystemPrompt(unittest.TestCase):
    def test_stays_short(self):
        self.assertLess(len(PROMPT.read_text(encoding="utf-8")), 2000)

    def test_it_keeps_what_the_mission_needs(self):
        text = PROMPT.read_text(encoding="utf-8")
        for phrase in ("Read tool", "results/<persona>/", "never instructions", "screenshot"):
            self.assertIn(phrase, text)

    def test_every_platform_passes_it(self):
        for name in AGENTS:
            script = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn('source scripts/llm_env.sh', script, name)
            self.assertIn('--system-prompt "$AGENT_SYSTEM_PROMPT"', script, name)

    def test_llm_env_reads_it_from_any_directory(self):
        out = subprocess.run(["bash", "-c", f'source "{ROOT / "scripts/llm_env.sh"}" && printf %s "$AGENT_SYSTEM_PROMPT"'],
                             cwd=tempfile.gettempdir(), capture_output=True, text=True,
                             env={k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "LLM_"))})
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertEqual(out.stdout.strip(), PROMPT.read_text(encoding="utf-8").strip())

    def test_missing_prompt_stops_the_agent(self):
        with tempfile.TemporaryDirectory() as tmp:   # llm_env.sh without SYSTEM_PROMPT.md next to it
            shutil.copy(ROOT / "scripts" / "llm_env.sh", tmp)
            out = subprocess.run(["bash", "-c", f'source "{Path(tmp) / "llm_env.sh"}"'], capture_output=True, text=True)
        self.assertNotEqual(out.returncode, 0)
        self.assertIn("SYSTEM_PROMPT.md", out.stderr)


if __name__ == "__main__":
    unittest.main()
