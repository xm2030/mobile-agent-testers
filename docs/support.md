# Support, versions and exit

What is tested, what is pinned, how to update, and how to remove the tool.

## Support policy

- One maintainer, plus outside contributors. Answers on issues within a few days, security reports within 7 days ([SECURITY.md](../SECURITY.md)).
- Fixes go to the latest release only. Releases follow [CHANGELOG.md](../CHANGELOG.md); a change that breaks a workflow input or a file format is named there under the version that makes it.
- "Tested" below means run in this repository's CI or in a public run of [docs/runs/](runs/). "Should work" means the code path exists and has offline tests, but no recent real run.

## Version matrix

| Part | Version | Status |
|---|---|---|
| Python, for the scripts and `collect.sh` | 3.9 to 3.13 | tested in CI on 3.9 and 3.13 |
| GitHub runner, Android testers | `ubuntu-latest` | tested |
| Android emulator | API 29 to 35 (Android 10 to 15), `google_apis`, x86_64 | tested: the 10 Android personas cover each level |
| GitHub runner, iOS testers | `macos-15`, latest Xcode on the image | tested; Xcode is not pinned, so a new image can change the Simulators |
| iOS Simulator | iOS 18 | tested: the 10 iOS personas |
| GitHub runner, web testers | `ubuntu-24.04` | tested (Playwright does not install on 26.04 yet) |
| Playwright, web testers | 1.58.0, pinned | tested |
| Maestro, replay and map check | 2.12.1, pinned | tested on Android only |
| Claude Code | latest from npm at each run | not pinned: a new release can change cost or behavior ([request size](runs/request-size-2026-12.md) measured on 2.1.346) |
| Codex CLI | latest, only with `model=codex:...` | should work on Android and web; iOS refuses it for now |
| Model | Sonnet by default; Opus, Haiku, any Anthropic-compatible API | Sonnet tested in every published run; Haiku measured for cost only |
| Java, for Gradle builds | Temurin 17 | tested |
| App frameworks | Flutter, React Native, Expo, native Kotlin and Swift, Kotlin Multiplatform, Capacitor, .NET MAUI, NativeScript | Flutter (LocalSend) and Expo (the demo app) built and tested in public runs, a prebuilt Kotlin APK (AnkiDroid) tested; the others have offline build tests |
| Other CI | GitLab CI, Android only, manual job on a runner with KVM | should work; no public run yet |
| Physical phones, self-hosted runners | | not supported |

## Updating

Your testers repo was created from this template, so it does not update on its own and does not share its git history. To take a new release, copy the tool's files from it and keep your own briefs, personas and traces:

```bash
git remote add upstream https://github.com/pierridotite/mobile-agent-testers   # once
git fetch upstream --tags
git checkout v0.3.1 -- scripts tests .github/workflows SYSTEM_PROMPT.md   # the release you want
python3 -m unittest discover -s tests -q
```

Read the release's CHANGELOG section first for renamed inputs, and check `git diff --staged` before you commit.

## Exit cost

Removing the tool leaves nothing behind outside your testers repo:

- Delete the testers repo, or its workflow file. No service, server or account of ours to cancel.
- Delete the secrets it used (`CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`, `ARTIFACT_PASSPHRASE`, `SOURCE_REPO_TOKEN`, `BUILD_ARGS`, `REPLAY_PARAMS`), and revoke the Claude token if you made one for it.
- Delete the key pair in `~/.mobile-agent-testers/` on your machine once you no longer need old results.
- What you keep stays usable without it: reports are Markdown and PNG, findings are JSON, and the compiled replays are plain [Maestro](https://maestro.dev) flows that run with `maestro test` and no model. The trace format is the open [ECR](https://github.com/pierridotite/explore-compile-replay) format, MIT licensed.

The app under test is never changed: no SDK, no dependency, no code added to it.
