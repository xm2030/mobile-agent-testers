# Scope, adoption and roadmap

## What it is for

Finding what nobody thought to test in a mobile app: layouts that break at large text, flows that confuse a new user, missing translations, silent failures, on many device and language settings at once. Each finding comes with screenshots, so a person can check it in a minute.

## What it does not do

- **Replace your E2E suite.** Payments, authentication, data integrity and any invariant you cannot afford to break need tests you write and maintain (Maestro, Appium, Espresso, XCUITest). The agents explore; they do not prove that a flow is correct.
- **Gate a release on its own.** An agent run is not deterministic and its findings can be wrong. Keep it non-blocking in CI. Only a compiled replay that passed is a deterministic check, and replay is still experimental.
- **Guarantee coverage.** Two runs never take the same path. Coverage is what the [map](dashboard.md) shows for that run, not more.
- **Test performance, load or security of your app.** It reads screens; it does not measure frame times, stress a backend or look for vulnerabilities.
- **Run on physical phones or device farms.** Emulators and Simulators on GitHub's runners only, and GitLab CI for Android.
- **Host or keep your data.** There is no server. Results are encrypted on the runner and decrypted only on your machine ([PRIVACY.md](../PRIVACY.md)).
- **Work without maintenance.** Briefs, personas and kept traces need updates when the app changes, and model or tool releases change costs. Budget some time for that, like for any test tool.

## Adopting it in three steps

1. **Shadow.** Run it by hand, or on a schedule, on a release build, with no effect on your pipeline. Start with 2 to 4 personas on the demo brief; read the reports and decide whether the findings are worth the model usage (about $0.15 to $0.55 per phone in the [published runs](runs/)).
2. **Triage.** Keep the personas that found real issues, write a brief for the features you care about, and turn confirmed findings into issues ([scripts/draft_issues.py](../scripts/draft_issues.py), dry-run by default). Still non-blocking.
3. **Compile and replay (Android, experimental).** For a bug worth keeping, compile the agent's path to a Maestro flow and replay it with no model ([docs/replay.md](replay.md)). Only a flow that replays green on a fresh emulator is worth a check. See [failure modes](failure-modes.md) before you rely on one.

You can stop at any step. Leaving costs little: [exit cost](support.md#exit-cost).

## Roadmap

In order. Each item is an issue or will get one.

1. **Repeated runs, published in series.** The same run N times on the same build: share of replays that pass, findings confirmed by hand, cost per run (median and spread), and environment failures. Started in [the reliability ledger](reliability.md), from the runs already made; it grows with each new series.
2. **Replay that survives first-launch state.** Permission screens and first-launch dialogs stop most replays today (AnkiDroid: 0 of 10). Start each replay from a known state and record that state in the trace.
3. **Pin Claude Code** to a tested version, with an input to choose another.
4. **Cheaper models, measured on quality**, not only cost: the demo app's planted bugs as a benchmark ([#20](https://github.com/pierridotite/mobile-agent-testers/issues/20)).
5. **Replay on iOS.**

Not planned: physical device farms, and anything that requires adding an SDK to your app.
