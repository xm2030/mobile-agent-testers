# What every turn sends before the history

How much of what an agent reads again on every turn is Claude Code's own, measured on 18 December 2026 for [#43](https://github.com/pierridotite/mobile-agent-testers/issues/43). Every request of a run starts with the same block: the system prompt, the tool descriptions and the opening message. The history comes after it: each screenshot, element list and answer so far.

| | |
|---|---|
| Claude Code | 2.1.346, model `sonnet` |
| How | [scripts/request_size.py](../../scripts/request_size.py) runs `claude -p` once with the agents' flags against a stand-in for the API on 127.0.0.1 and records the request. No model is called and no key is needed. |
| Setup | a throwaway home and config folder and an empty working folder, like a fresh runner: nothing of a user's own CLAUDE.md, plugins or MCP servers is counted |
| Tokens | characters of the JSON sent, divided by 4: an estimate, Claude's own count differs a little |
| Raw data | [data/request-size-2026-12.json](data/request-size-2026-12.json) |

## The fixed block, before and after the two cuts

"Before" is the same command with Claude Code's own system prompt and all its tools, as the agents ran before 3d64a47 (`--tools`) and #79 (`SYSTEM_PROMPT.md`), on today's Claude Code.

| Part | Before | Now |
|---|---|---|
| System prompt | ~1,750 (Claude Code's, written for coding) | ~330 (SYSTEM_PROMPT.md) + ~30 (Claude Code's two lines) |
| Tool descriptions | ~8,000 (11 tools and a placeholder) | ~2,050 (Bash ~1,090, Read ~490, Edit ~250, Write ~170, a placeholder ~50) |
| Reminders Claude Code adds to the first message | ~2,460 | ~390 (the environment and, read by hand in the recorded request, a note on git commit attribution a tester never uses) |
| The opening prompt (ours) | ~70 | ~70 |
| **Total** | **~12,300** | **~2,900** |
| Of which Claude Code's own | ~12,200 | ~2,500 |

The two cuts took about 9,400 tokens off every turn. Of what is left of Claude Code's own, the largest part is the description of the Bash tool (~1,090 of ~2,500).

## Against a real turn

The ~24,000 tokens a turn of [cost-2026-12.md](cost-2026-12.md) are what each turn read from the prompt cache in the 20 LocalSend explorations of the paper, before both cuts and on an older Claude Code. That Claude Code's fixed block was not measured. If it was about the size of today's (12,300 tokens with the same setup), roughly half of those 24,000 was the fixed block and half the run's history.

Now the fixed block is about 2,900 tokens, and Claude Code's own part about 2,500. With the same history, an average turn would read about 15,000 tokens. Claude Code's own part would then be about one sixth of it, and the history the rest. Trimming the system prompt or the tools further saves little. The larger cut now is the history: old tool results ([#43](https://github.com/pierridotite/mobile-agent-testers/issues/43)) and the screenshots ([#41](https://github.com/pierridotite/mobile-agent-testers/issues/41)).

This page measures the fixed block only. No agent ran for it, so the share in a real run is an estimate until a run gives it. To get it for any run, after `bash scripts/collect.sh <run id>`:

```bash
python3 scripts/request_size.py --agent-output runs/<run id>/<job>/results/agent-output.json
```

That divides the prompt tokens Claude Code reported by its turns, and prints the fixed block's share of an average turn. It prints counts only.

## Run it yourself

```bash
python3 scripts/request_size.py                         # the agents' setup today
python3 scripts/request_size.py --claude-code-defaults  # Claude Code's own system prompt and tools
python3 scripts/request_size.py --json sizes.json       # the same, also as JSON
```

Claude Code changes its prompts and tool descriptions between versions: the numbers above are for 2.1.346.
