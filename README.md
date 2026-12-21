<div align="center">

<img src="assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 AI testers on 20 different phones, in parallel, on GitHub's free runners.**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[Examples](docs/examples.md)** · **[Dashboard demo](https://pierridotite.github.io/mobile-agent-testers/)** · **[Compare](docs/compare.md)** · **[FAQ](docs/faq.md)** · **[Personas](personas.json)** · **[Contributing](CONTRIBUTING.md)**

<sub>English · [简体中文](i18n/zh-CN/README.md) · [日本語](i18n/ja/README.md) · [Español](i18n/es/README.md) · [Português](i18n/pt-BR/README.md) · [Tiếng Việt](i18n/vi/README.md) · [Türkçe](i18n/tr/README.md) · [Deutsch](i18n/de/README.md) · [हिन्दी](i18n/hi/README.md) · [한국어](i18n/ko/README.md) · [العربية](i18n/ar/README.md) · [Русский](i18n/ru/README.md) · [Bahasa Indonesia](i18n/id/README.md) · [Italiano](i18n/it/README.md) · [Svenska](i18n/sv/README.md) · [Polski](i18n/pl/README.md) · [Shqip](i18n/sq/README.md)</sub>

<sub>Part of the agent testers built on ECR: **mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [home page](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/linkedin-follow-dark.svg"><img src="assets/linkedin-follow-light.svg" alt="Follow Pierre Raffalli on LinkedIn" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-button-dark.svg"><img src="assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

</div>

<p align="center"><a href="assets/launch-video.mp4"><img src="assets/launch-video.gif" alt="Launch video, 26 seconds. First, real screen recordings of 20 AI testers using LocalSend at the same time: 10 Android emulators and 10 iOS Simulators in 14 languages, each phone showing how many issues it reported, 103 in all. Then the dashboard's map of the demo app: every screen, one colored lane per tester, a bug turned into a test, and a path replayed with no model. Opens the video with sound." width="100%"></a><br>

**In short.** Each tester is a Claude Code agent with its own Android emulator or iOS Simulator on GitHub Actions. It plays a persona (iPhone SE in Swedish at the largest text size, Pixel 7 at 200%, iPad in German, Arabic right to left...), uses your app like a new user or follows the feature you point it at, and writes a bug report with screenshots. It finds what nobody thought to test. Flutter, React Native, Expo, native Kotlin and Swift, Kotlin Multiplatform, Capacitor and .NET MAUI.

**What it is not.** Not a replacement for the E2E tests of payments, login or data integrity: agent runs are not deterministic and a finding can be wrong, so keep them non-blocking. Not a guarantee of coverage, not a performance or security test of your app, and not maintenance-free: briefs and kept traces follow your app. [docs/scope.md](docs/scope.md)


> [!TIP]
> **Testing a website?** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) runs persona testers in desktop and phone browsers from Claude Code, and turns each path into a Playwright test.

## Quick start

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

Then on your own app:

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

Or let Claude set it up for you: `/plugin marketplace add pierridotite/mobile-agent-testers`, then `/plugin install mobile-agent-testers@mobile-agent-testers`.

Every input (builds, briefs, bug reports, cheaper models, build arguments, video) and the supported frameworks: [docs/configuration.md](docs/configuration.md).

<details>
<summary>What the demo run finds</summary>

The demo app has [11 deliberate bugs](demo-app/BUGS.md). In [one run](docs/runs/), the 4 demo testers found 9 of them (2 to 7 minutes per agent, about 21 minutes for the whole run, builds included), plus real issues nobody planted (a button under the Android nav bar, no data kept after a relaunch). Model usage: $0.87 for the 4.

</details>

## Cost, time and limits

Measured on the 30 Sonnet agents of the two largest published runs ([LocalSend](docs/runs/localsend-20.md), [AnkiDroid](docs/runs/ankidroid-10.md)), every agent counted:

- **Model usage per phone:** median $0.27, 90th percentile $0.48, highest $0.56. Since the cache and tool cuts of December, the same LocalSend agents cost $0.14 each ([cost page](docs/runs/cost-2026-12.md)). On a Claude subscription this counts against your plan instead.
- **Agent time per phone:** median 4 minutes, 90th percentile 8 minutes, plus the build and the boot of each device. GitHub's runners are free for public repos; on a private repo, macOS minutes count ten times.
- **Stop rules:** at most 400 turns per agent, 120 minutes per job, hosts you list in `block_hosts` dropped inside the phone.
- **Repeated runs:** the same 10 personas run twice cost $2.19 and $2.08; kept paths replayed on an unchanged build gave what they recorded 137 times out of 140; reports that came from the test setup, not the app: 4 of 103 on LocalSend, 17 of 83 on AnkiDroid. Whether two runs find the same bugs is not measured yet. Every number with its run: [the reliability ledger](docs/reliability.md).

What breaks most often, and how each case shows up on the run page instead of passing silently: [docs/failure-modes.md](docs/failure-modes.md). Replays of an agent's path are experimental: 4 of 10 replayed first time on LocalSend, 0 of 10 on AnkiDroid, where a screen shown only at first launch stops them.

## Security and data

The app under test is treated as untrusted. Each agent can only use the tools of its brief (`adb` on its own disposable emulator, a screenshot script, a typing script) and write under `results/`. Reports, screenshots and traces are encrypted on the runner with your public key; the public log shows counts and statuses only. There is no server and nothing is added to your app. Components and trust boundaries: [docs/architecture.md](docs/architecture.md). Reporting a vulnerability: [SECURITY.md](SECURITY.md).

The tool tests itself: 421 offline tests on Python 3.9 and 3.13 at every push, about 90 of them on these boundaries (symlinks and `..` in archives, XML entities, secrets kept off command lines, the agents' allowed tools). [docs/self-tests.md](docs/self-tests.md)

## Adopting it

1. **Shadow:** run it by hand or on a schedule on a release build, outside your pipeline. Read the reports and decide whether they are worth the cost.
2. **Triage:** keep the personas that found real issues, write a brief for your key features, and turn confirmed findings into issues ([scripts/draft_issues.py](scripts/draft_issues.py)).
3. **Compile and replay** (Android, experimental): a bug worth keeping becomes a [Maestro](https://maestro.dev) flow that replays with no model ([docs/replay.md](docs/replay.md)).

Supported versions (Python, emulator API levels, iOS, Xcode, Maestro, Playwright, Claude Code) and how to update: [docs/support.md](docs/support.md). To remove it, delete the repo and its secrets; reports, findings and compiled flows stay readable without it ([exit cost](docs/support.md#exit-cost)).

## What it does

Each persona explores your app like a new user and reports what gets in the way, with numbered screenshots. A run can also follow one feature end to end, reproduce a bug report, write an improvement report, compare two versions or test a website on phones. One use per run, set with the inputs above.

<details>
<summary>The six uses, one by one</summary>

| Use | What you get |
|---|---|
| **Explore like new users** (default) | Each persona tries to reach its goal and reports what gets in the way, with numbered screenshots. |
| **Run one feature end to end** | Your brief sends every agent through a whole mechanic: taps, swipes, typing, relaunches, deep links. [AnkiDroid's](briefs/ankidroid.md) found the Back field of a new card hidden behind the keyboard. |
| **Reproduce a bug report** | Each phone answers yes, no or unclear, with screenshots ([brief](briefs/reproduce.md)). |
| **Get an improvement report** | Where each persona hesitated, what it expected, what to change first ([brief](briefs/improve.md)). |
| **Compare two versions** | The same personas on two branches or builds, then one table of goals, scores and issues ([how](docs/compare-versions.md)). |
| **Test a website on phones** | The same personas in a phone's browser, on any site or web app. It runs on free Linux runners ([configuration](docs/configuration.md)). |

</details>

Any Anthropic-compatible model works, from Claude Haiku to OpenRouter, DeepSeek, Kimi, GLM, MiniMax or Qwen; findings are only as good as the model's reading of screenshots ([docs/cheaper-models.md](docs/cheaper-models.md)). Maestro or Appium run the tests you write; these agents look for what nobody thought to test ([how it compares](docs/compare.md)).

## See every screen on one map

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="assets/dashboard.png" alt="The map of LocalSend: every screen as a card, read left to right from the launch, a colored line for each tester, dashed lines where only the robot went, an overview on the right" width="100%"></a>

Every screen the testers reached, with the path of each one in its own color and a heat map of where they tapped. Pick a device in the Device menu to see the screens in its shape (phone or tablet) and its own heat map. Comment a screen, or turn what is wrong on it into a check.

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/demo-try-dark.svg"><img src="assets/demo-try-light.svg" alt="Try the live demo in your browser" width="190" height="54"></picture></a></p>

On your own run: `python3 scripts/dashboard.py runs/<id>`. It runs on your machine and the results never leave it ([docs/dashboard.md](docs/dashboard.md)).

## Every bug becomes a test

A tester that finds a bug took a path no script would have written. Each Android tester keeps that path as a trace, with each tap named after the element under the finger. With `-f replay_path=true`, the path replays on the same phone right after the agent, with no model. A check added on the map makes the bug part of the test: the replay says `bug` while it is there and `fixed` once it is gone ([docs/replay.md](docs/replay.md)).

The traces follow Explore-Compile-Replay (ECR), my open format that compiles an agent's path into a [Maestro](https://maestro.dev) flow. Android only for now. ECR has its own repository and a paper, measured on LocalSend with traces these testers recorded: no injected regression ended green, and a one-step repair was accepted for 25 of the 26 traces broken by a reworded text.

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/paper-button-dark.svg"><img src="assets/paper-button-light.svg" alt="Read the ECR paper on Zenodo" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ecr-repo-button-dark.svg"><img src="assets/ecr-repo-button-light.svg" alt="Open the ECR repository on GitHub" width="250" height="40"></picture></a>
</p>

<details>
<summary>Cite the paper (BibTeX)</summary>

```bibtex
@misc{raffalli2026ecr,
  title     = {Explore, Compile, Replay: Turning Persona-Driven Agent Explorations into Deterministic Tests},
  author    = {Raffalli, Pierre},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24565285},
  url       = {https://doi.org/10.5281/zenodo.24565285},
  note      = {Preprint}
}
```

</details>

## Real runs

Open-source apps, with nothing planted. On [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k stars), 20 phones in 14 languages found 46 distinct bugs in 69 minutes, for $4.62 of model usage. One is a blocker: on an iPhone SE in Swedish at the largest text size, you can't send a text message at all.

<details>
<summary>The three runs: LocalSend, AnkiDroid, Flutter's animations sample</summary>

| App | Phones | What the agents found | Time, model usage |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend) (Flutter, 100k stars) | 20: 10 Android, 10 iOS, 14 languages | 46 distinct bugs, 1 blocker: on an iPhone SE in Swedish at the largest text size, you can't send a text message at all | 69 min, $4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android) (Kotlin, 12k stars, release APK) | 10 Android | 43 distinct issues, among them answer buttons cut in half at 200% font and "Get started" left in English in three languages | under 10 min, $4.69 |
| [Flutter's animations sample](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 Android, 1 iOS | The same typo, reported by both agents on their own, and an app that ignores dark mode | 19 min, $0.47 |

</details>

34 of LocalSend's 46 bugs had nothing to do with text size or accessibility: broken flows, silent failures, missing translations, tablet layouts. Screenshots, every finding and the commands to run them again: [docs/examples.md](docs/examples.md).

**Tested your own app?** [Add it to this list](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml): the app, the phones, what the agents found, and a public link (your run, or the issue you opened in the app's repository). Apps with a bug reported upstream come first. Once it is listed, put [the badge](docs/share.md#the-badge) in your README.

## Contributing

[Issues are ready to take](https://github.com/pierridotite/mobile-agent-testers/issues/9), some of them [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue): new personas, another agent CLI, GitLab CI, translations. Comment on the one you take so two people don't build the same thing. [CONTRIBUTING.md](CONTRIBUTING.md) says where each one starts and how to test it offline. Merged a pull request, or ran it on your app? [Show your work](docs/share.md).

## Hosted version for teams (exploring)

The workflow here stays free, open source and complete. I'm exploring a hosted version for teams with private apps: macOS runners included (on a private repo, GitHub counts each macOS minute ten times) and a web dashboard to share the reports with the whole team, product managers included.

Would that help your team? [Answer three questions](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml) or [write to me on LinkedIn](https://www.linkedin.com/in/pierre-raffalli/). Already ran it on your app? [Tell me what it found and what got in the way](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml).

## Star history

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History Chart"></picture></a>

## Credits

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## Contributors

Thanks to everyone who has contributed. Want to help? [Start here](CONTRIBUTING.md).

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="Contributors" /></a>

Made by Pierre Raffalli · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · MIT license
