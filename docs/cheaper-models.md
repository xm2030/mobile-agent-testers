# Cheaper models

Each agent drives a phone by looking at screenshots and deciding what to do next, for about 30 actions. Two abilities of the model decide what a run is worth:

- **Reading images.** Every screenshot reaches the model as an image. A model that reads them poorly misses cut text, hidden buttons and untranslated labels, or reports ones that aren't there. A model with no image input gets a text placeholder instead of the screen: the agent is blind and the run is worthless.
- **Reasoning.** The agent has to plan, notice that a tap did nothing, try another way, and tell a bug in the app from a quirk of the emulator. A weaker model gives up sooner, repeats itself and reports more false positives.

So a cheaper model is a trade: more phones or more runs for the same money, and fewer, less reliable findings per phone. Open the screenshots before you file anything.

## 1. Claude Haiku: same setup, smaller bill

Run with `-f model=haiku`. Nothing else changes: same tools, same screenshots, same secrets (Claude subscription or API key).

At API list prices (November 2026), Claude Haiku costs $0.10 per million input tokens and $0.50 per million output tokens for requests up to 100K tokens, and $0.50 / $2.50 beyond, against $2 / $10 for Claude Sonnet, the default. An agent sends its history again with every action, so long sessions go past 100K tokens: expect 4 to 20 times less than Sonnet, depending on the length of the session. On a subscription, Haiku uses less of your plan's limits.

Good for many phones on an app you already know, a quick check before a release, or a second reproduction pass. Keep Sonnet or Opus for a first look at an app, for complex features and for anything you will file.

## 2. Any Anthropic-compatible API

Claude Code can talk to any API that speaks Anthropic's Messages format. Several providers offer one, often for less, and some are easier to pay for in China.

1. Create a key with the provider and add it as the `LLM_API_KEY` secret: `gh secret set LLM_API_KEY`.
2. Run with `-f llm_base_url=<base URL> -f model=<the provider's model name>`. Start with one persona:

```bash
gh workflow run agent-testers.yml -f llm_base_url=https://openrouter.ai/api -f model=<a model with image input> \
  -f android_personas=anna -f ios_personas=none
```

| Provider | `llm_base_url` | Image input |
|---|---|---|
| OpenRouter | `https://openrouter.ai/api` | One key for hundreds of models (Gemini, Qwen, GLM, Kimi...): pick one that takes images |
| DeepSeek | `https://api.deepseek.com/anthropic` | Depends on the model: some replace images with a text placeholder |
| Moonshot (Kimi) | `https://api.moonshot.ai/anthropic` | Check the model you pick |
| Z.ai (GLM) | `https://api.z.ai/api/anthropic` | Check the model you pick |
| MiniMax | `https://api.minimax.io/anthropic` | Some models only |
| Alibaba Cloud (Qwen) | `https://dashscope-intl.aliyuncs.com/apps/anthropic` | Check the model you pick |

Model names, prices and image support change often, and mainland China has its own endpoints: check the provider's documentation before a run.

With `llm_base_url` set, [scripts/llm_env.sh](../scripts/llm_env.sh) sends every request of the agent to that URL with your key, uses your model for Claude Code's small background requests too, and leaves your Claude secrets out of that run. The key never appears in the logs.

Then open that persona's screenshots and report. Did it see the screen? Did it get past the onboarding? Are the findings real? Claude Code is built and tested with Claude models, and OpenRouter's own guide warns that other models may not work as well: one may stop early, loop, or fail a tool call. That is a limit of the model, not of your setup.

## OpenAI-compatible APIs (`/v1/chat/completions` and `/v1/responses`) for GPT and local models (Qwen, etc.)

With `-f model=openai:<model>` or `-f model=openai-responses:<model>`, [scripts/openai_agent.py](../scripts/openai_agent.py) runs a pure-Python tester loop on Android, iOS and web without extra CLI downloads:

- **`openai:<model>`**: uses `/v1/chat/completions` by default (compatible with GPT relays, OpenRouter, OneAPI/NewAPI, vLLM, Ollama, SGLang, LM Studio, Qwen-VL, etc.). If `llm_base_url` ends with `/responses`, it automatically switches to `/v1/responses`.
- **`openai-responses:<model>`**: forces `/v1/responses`.

1. Store your relay or OpenAI key in `LLM_API_KEY` (or `OPENAI_API_KEY`): `gh secret set LLM_API_KEY` (for local unauthenticated servers on `http://127.0.0.1:...` with `llm_base_url`, the key may be omitted).
2. Run with a vision-capable GPT or open-source model (e.g. `gpt-4o`, `qwen2.5-vl-72b-instruct`):

```bash
gh workflow run agent-testers.yml -f llm_base_url=https://your-relay.example/v1 -f model=openai:gpt-4o \
  -f android_personas=anna -f ios_personas=none
```

## Codex CLI instead of Claude Code

With `-f model=codex:<model>` the Android, iOS and web testers run on [Codex CLI](https://github.com/openai/codex) and an OpenAI `/v1/responses` model instead of Claude Code. Plain `-f model=codex` uses Codex's default model. You can also pass `-f llm_base_url=<url>` to point Codex CLI at a custom `/v1/responses` relay (key in `OPENAI_API_KEY` or `LLM_API_KEY`).

1. Add your OpenAI API key as the `OPENAI_API_KEY` secret: `gh secret set OPENAI_API_KEY` (or `LLM_API_KEY` when using `llm_base_url`). The workflow gives it only to the agent steps, and only when the model starts with `codex`. [scripts/codex_agent.py](../scripts/codex_agent.py) then hands it to the Codex process alone, as `CODEX_API_KEY`.
2. Run one persona first (leave `llm_base_url` empty for official OpenAI, or set it for a `/v1/responses` relay):

```bash
gh workflow run agent-testers.yml -f model=codex:<an OpenAI model with image input> \
  -f android_personas=anna -f ios_personas=none
```

The agent gets the same mission and commands as with Claude Code. [scripts/codex_agent.py](../scripts/codex_agent.py) builds Codex's setup from the same allowed-tools list, in a throwaway `CODEX_HOME`, so no user config, AGENTS.md, plugins, MCP servers or web search are loaded:

- **Allowed commands.** `adb` (Android) and the brief's own scripts run outside Codex's sandbox through execpolicy rules. On iOS, `gesture.sh`, `screen.py` and `type.py` drive the simulator through `xcrun simctl` and AXe. On the web, they drive the browser on 127.0.0.1, which the sandbox's network would refuse. A script is allowed by its full path only. `sleep`, `ls` and `mkdir` stay inside the sandbox.
- **Everything else** runs in Codex's `workspace-write` sandbox, started in `results/`:
  - it can write only under `results/`, not in `/tmp`;
  - it has no network;
  - it gets no environment variable named like a key, a token or a secret.
- **Approvals.** The approval policy is `never`: nothing is approved beyond these rules, and `--dangerously-bypass-approvals-and-sandbox` is never used.

One difference with Claude Code: Codex's sandbox cannot limit **reads** to the files the brief names. A command can read the repository and system files. The checkout keeps no token (`persist-credentials: false`) and the keys are not in the commands' environment. On the web, a sandboxed command could read the browser's key file, but it has no network to use it with. Codex's newer permission profiles can limit reads, but in Codex 0.174 to 0.179 a profile also keeps the allowed commands inside the sandbox, where `adb` cannot reach the emulator.

`agent_status.py`, `ecr_trace.py` and `map_stats.py` read the result line `codex_agent.py` writes, which has the same shape as Claude Code's. Codex's own events are kept in `results/agent-events.jsonl`. `map=robot+haiku` skips the Haiku step with Codex, and `repair` stays on Claude models.

For a local run with a ChatGPT sign-in instead of a key, set `CODEX_AUTH_FILE=~/.codex/auth.json`. A copy goes to the throwaway `CODEX_HOME` and is deleted at the end.

## OpenCode instead of Claude Code (Android)

With `-f model=opencode:<provider>/<model>` the Android testers run on [OpenCode](https://opencode.ai) and a model of any provider that takes an API key, for example `opencode:openrouter/<model>`. `opencode models` lists the names. iOS and web do not run OpenCode yet and stop with an error if you pick it.

1. Add the provider's API key as the `LLM_API_KEY` secret: `gh secret set LLM_API_KEY`. [scripts/opencode_agent.py](../scripts/opencode_agent.py) gives it to OpenCode in a file, so it is not in the environment of OpenCode or of its commands. The read tool cannot open that file, and no allowed command can copy it.
2. Run one persona first and leave `llm_base_url` empty:

```bash
gh workflow run agent-testers.yml -f model=opencode:<provider>/<a model with image input> \
  -f android_personas=anna -f ios_personas=none
```

The workflow installs OpenCode 2.6.4 from its GitHub release and checks its SHA-256. The agent gets the same mission and commands as with Claude Code. OpenCode has no sandbox: like Claude Code, it is limited by permission rules, which [scripts/opencode_agent.py](../scripts/opencode_agent.py) builds from the same allowed-tools list. They start with a deny of everything, and OpenCode uses the last rule that matches:

- **Allowed commands.** `adb shell`, `exec-out`, `logcat` and `devices`, the brief's own scripts and `sleep`. A script is allowed by its full path only. OpenCode checks each part of a command, so pipes, `;`, `&&` and `$(...)` are refused. OpenCode does not check the paths a command names, so:
  - redirections, `$` and backticks are refused: `>` could write anywhere, and `$NAME` would show the environment to the model. Text with `<`, `>` or `$` cannot be typed with `type.py`;
  - `ls` and `mkdir` are left out: `screen.py` and the write tool make their own folders;
  - every other adb command is refused, also after an option like `-s`: `push`, `pull` or `keygen` could copy the key or overwrite a script. The brief needs none of them. Where it pipes `adb logcat` to `tail`, the agent is told to use `adb logcat -t`.
- **Files.** The read tool opens only the files the brief names and `results/`. The write and edit tools write only under `results/`.
- **Setup.** OpenCode runs with a private server and a throwaway config holding only this agent. It loads no project config, AGENTS.md, CLAUDE.md, MCP server or plugin, and does not update itself. Its data and cache folders are throwaway too.
- **Environment.** Commands get no variable named like a key, a token or a secret.

`agent_status.py`, `ecr_trace.py` and `map_stats.py` read the result line `opencode_agent.py` writes, which has the same shape as Claude Code's. OpenCode's own events are kept in `results/agent-events.jsonl`. `--max-turns` stops OpenCode after that many tool calls: its own step limit ends on an assistant message, which Claude models refuse. `map=robot+haiku` skips the Haiku step with OpenCode, and `repair` stays on Claude models.

For a local run with your OpenCode sign-in, leave `LLM_API_KEY` empty: OpenCode keeps its own data folder, where the sign-in lives, and only its config is replaced.

## 3. Spend less with any model

### Where the money goes

Measured on the 20 LocalSend explorations of the ECR paper (Claude Sonnet, 17 to 46 turns, $0.16 to $0.36 each, $4.24 in all), from the token counts Claude Code reports:

| Part of the bill | Share | Why |
|---|---|---|
| Writing the prompt cache | 49% | Each turn adds a screenshot and an element list, written once to the cache |
| Reading the prompt cache | 28% | Each turn reads again Claude Code's instructions, the tool list and the history so far, about 24,000 tokens |
| The agent's answers | 23% | About 200 tokens per turn |

Two changes cut that bill with no change to what the agent sees or does. [scripts/llm_env.sh](../scripts/llm_env.sh) applies both to every run:

- **The 5-minute cache.** These runs wrote the 1-hour cache, which costs twice the input price to write, against 1.25 times for the 5-minute one. An agent's turns come seconds apart, so the short one is enough: `FORCE_PROMPT_CACHING_5M=1`. On the runs above, that is about 18% less.
- **Only the tools the agents use.** Each request carried the description of every built-in tool of Claude Code, though the agents may only use `Bash`, `Read`, `Write` and `Edit`. The agents now get these four only (`--tools`), so every turn reads fewer tokens.

Measured on 2 December 2026, same LocalSend APK and the same 10 Android personas (runs [46881439882](https://github.com/pierridotite/mobile-agent-testers/actions/runs/46881439882) and [46881426425](https://github.com/pierridotite/mobile-agent-testers/actions/runs/46881426425), costs as the public log rounds them):

| | Turns per agent | Cost per agent | Cost per turn |
|---|---|---|---|
| Sonnet, before (the 20 runs above) | 25 | $0.21 | $0.0085 |
| Sonnet, with both changes | 24 | $0.14 | $0.0059 (31% less) |
| Haiku, with both changes | 41 | $0.03 | $0.0007 |

Haiku takes more turns and more screenshots for the same mission, and still costs about 5 times less than Sonnet. Whether its reports are as good has not been checked yet. The whole measurement is in [runs/cost-2026-12.md](runs/cost-2026-12.md).

With the short system prompt as well, every turn now starts with about 2,900 tokens, against about 12,300 with Claude Code's defaults. Most of what a turn reads is the run's own history: [runs/request-size-2026-12.md](runs/request-size-2026-12.md) measures it with `scripts/request_size.py`, offline and free.

### Haiku first, a larger model only where it is needed

With `map=robot+haiku` (Android, [docs/dashboard.md](dashboard.md)), the robot maps what it can with no model, Claude Haiku tries the forms the robot could not pass, and your `model` (Sonnet by default) is called only when Haiku opened no screen the robot had not found. `map-stats.json` keeps the cost of each try apart. How often Haiku gets through a form on its own has not been measured yet.

- Fewer phones: pick the devices that matter to you (`-f android_personas=anna,malik`).
- Shorter sessions: your brief can lower the budget of about 30 actions.
- The summary calls no model by default. With `SUMMARY_GROUPING=1` it groups duplicates with your local `claude` CLI, and `SUMMARY_MODEL=haiku` makes that call cheaper.
