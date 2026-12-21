# Reliability ledger

This page answers one question: when the same thing runs again, does it give the same result, and what does it cost? It does not show the best run. It puts every repeated run side by side, failures included.

Every number below comes from the public log of a run page, linked in the tables. `scripts/reliability.py` reads those logs and writes the tables; the data is in [runs/data/reliability.json](runs/data/reliability.json). The reports themselves stay encrypted, so the data keeps only counts, step numbers, stop types, persona names and trace ids.

```bash
python3 scripts/reliability.py fetch <run id>...   # add runs (needs gh)
python3 scripts/reliability.py history             # conclusions of every run and job (needs gh)
python3 scripts/reliability.py render              # rewrite the tables, offline
```

The tests run `render --check`, so the tables cannot drift from the data.

## Words used in the tables

- **Replay**: a kept trace run again on a phone by Maestro, with no model. It either gives what the trace recorded (`pass`, or `bug` when the trace records a known bug that is still there) or it stops: `target_not_found` (the element a step taps is not on the screen), `oracle_failed` (a check after a step does not hold).
- **False alarm**: a replay that stops on a build that did not change. Every replay in table 1 ran on an unchanged build, so every stop there is a false alarm.
- **First replay**: with `replay_path=true`, the path an agent just recorded is replayed once on the same phone, right after the agent. A path that does not pass there is not kept as a test.

## The tables

<!-- reliability:start -->

### 1. The same trace replayed again and again, no model

| Series | App and build | Traces | Replays | Gave what the trace recorded | False alarms on an unchanged app | Stops seen | Runs |
|---|---|---|---|---|---|---|---|
| Demo app, before 1b259aa | Tiny Todo (demo-app) at 4b0d2a9 | 2 | 40 | 35 (88%) | 5 | oracle_failed | [45691491055](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45691491055), [45691503497](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45691503497) |
| Demo app, after 1b259aa (the app is cleared before each replay) | Tiny Todo (demo-app) at cd31933 | 2 | 60 | 60 (100%) | 0 | none | [45696959001](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45696959001), [45696967906](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45696967906), [45696981152](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45696981152) |
| LocalSend, 20 replays per kept trace | LocalSend v1.19.0, the APK of the explorations | 7 | 140 | 137 (98%) | 3 | oracle_failed | [45717206733](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45717206733) |
| LocalSend, 3 replays per kept trace | LocalSend v1.19.0, built again from the same commit | 7 | 21 | 20 (95%) | 1 | oracle_failed | [45772317572](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45772317572) |

### 1b. A scripted tester on the demo app, then one replay (`replay-check.yml`)

| Series | Runs | Reached the replay | Replay passed | Did not reach the replay | Why | Runs |
|---|---|---|---|---|---|---|
| Demo app, 25 and 26 November, one at a time | 10 | 10 | 10 | 0 | none | 10 runs, listed in the data |
| Demo app, 10 runs started together on 18 December (main at 9483d87) | 10 | 8 | 8 | 2 | 2 builds: Maven Central answered 429 Too Many Requests to Gradle | 10 runs, listed in the data |

### 2. The first replay of a path an agent just recorded

| Agents | App and build | Paths replayed once | Passed | Stopped on | Stop types | Model usage of the agents | Runs |
|---|---|---|---|---|---|---|---|
| 10 personas, exploration, twice | LocalSend v1.19.0 | 20 | 10 (50%) | 7/12, 7/18, 9/14, 4/30, 21/27, 13/17, 11/20, 7/23, 15/15, 4/23 | target_not_found 10 | $4.27 for 20 | [45701272440](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45701272440), [45706788156](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45706788156) |
| 4 personas, rerun 5 times | LocalSend v1.19.0 | 20 | 12 (60%) | 7/20, 7/21, 7/22, 13/20, 9/22, 14/17, 9/24, 7/14 | target_not_found 8 | $3.90 for 20 | [45779353667](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45779353667), [45780731867](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780731867), [45780746421](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780746421), [45780760755](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780760755), [45780775770](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780775770) |
| 10 personas | LocalSend v1.19.1 | 10 | 4 (40%) | 7/13, 13/20, 7/8, 14/21, 13/18, 17/25 | target_not_found 6 | $1.27 for 10 | [50371068290](https://github.com/pierridotite/mobile-agent-testers/actions/runs/50371068290) |
| 10 personas | AnkiDroid 2.25.3, release APK | 10 | 0 (0%) | 3/67, 3/55, 3/52, 3/57, 3/62, 3/55, 3/55, 3/61, 3/41, 11/50 | target_not_found 10 | $2.42 for 10 | [50371056042](https://github.com/pierridotite/mobile-agent-testers/actions/runs/50371056042) |

### 3. The same agent run, started again

| Repeat of | Run | Agents | Model usage | Per agent, median (min to max) | Turns, median (min to max) | First replay passed |
|---|---|---|---|---|---|---|
| LocalSend v1.19.0, 10 personas, same inputs | [45701272440](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45701272440) | 10 | $2.19 | $0.20 ($0.18 to $0.36) | 22.5 (19 to 46) | 5 of 10 |
| LocalSend v1.19.0, 10 personas, same inputs | [45706788156](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45706788156) | 10 | $2.08 | $0.21 ($0.16 to $0.26) | 24.5 (17 to 30) | 5 of 10 |
| LocalSend v1.19.0, 4 personas, same brief and APK | [45779353667](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45779353667) | 4 | $0.99 | $0.23 ($0.21 to $0.31) | 29.5 (29 to 31) | 2 of 4 |
| LocalSend v1.19.0, 4 personas, same brief and APK | [45780731867](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780731867) | 4 | $0.72 | $0.17 ($0.12 to $0.26) | 23.5 (19 to 32) | 3 of 4 |
| LocalSend v1.19.0, 4 personas, same brief and APK | [45780746421](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780746421) | 4 | $0.78 | $0.21 ($0.16 to $0.21) | 25.5 (21 to 29) | 2 of 4 |
| LocalSend v1.19.0, 4 personas, same brief and APK | [45780760755](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780760755) | 4 | $0.75 | $0.18 ($0.17 to $0.21) | 24 (21 to 24) | 3 of 4 |
| LocalSend v1.19.0, 4 personas, same brief and APK | [45780775770](https://github.com/pierridotite/mobile-agent-testers/actions/runs/45780775770) | 4 | $0.66 | $0.17 ($0.15 to $0.18) | 24 (19 to 28) | 2 of 4 |

### 4. What one agent costs, every run with a cost line

| Agents with a cost line | Median per agent | 90th percentile | Highest | Median turns | Total |
|---|---|---|---|---|---|
| 133 | $0.16 | $0.25 | $0.36 | 25 | $21.04 |

### 5. Runner and environment failures

| Workflow | Runs | Runs that needed a second attempt | Build jobs failed | Device jobs | Device jobs failed | Device jobs cancelled |
|---|---|---|---|---|---|---|
| `agent-testers.yml` | 133 | 8 | 10 of 155 | 466 | 0 | 10 |
| `replay-check.yml` | 20 | 0 | in the device job | 20 | 2 | 0 |

From 2026-11-16 to 2026-12-18, every attempt counted.

<!-- reliability:end -->

## What the tables say

**A kept trace replays the same way on an unchanged build.** On LocalSend, 7 kept traces replayed 20 times each gave what they recorded 137 times out of 140. The 3 stops are one trace, `ravi-20261125T212224`, at the same step (a check after a Back), and the same trace stops there again on a rebuilt APK. So the false alarm rate on that set is 3 in 140, and all of it comes from one trace that should be fixed or dropped. The demo app shows where false alarms come from: before commit 1b259aa, the app was not cleared before each replay, and 5 of 40 replays stopped on data left by the previous one. Since that commit, 60 of 60.

**A path an agent just recorded often does not replay the first time.** On LocalSend, 22 of 40 paths passed their first replay (Nov., v1.19.0) and 4 of 10 on v1.19.1. On AnkiDroid, 0 of 10: 9 of the 10 stop at step 3, right after the app starts, because the screen asking for "All files access" that the agents saw is not reached the same way at replay. Almost every stop is `target_not_found`, most of them right after the agent typed text (`eraseText`, `inputText`), when a keyboard or a dialog it left open hides the next element. This is the weak point of the record and replay part today: the agents find bugs on every app, but only part of their paths become tests without help.

**The same agent run again costs about the same, and finds its way differently.** Two runs of the same 10 personas with the same inputs cost $2.19 and $2.08. The same 4 personas run 5 times cost $0.66 to $0.99 per run. Turns per agent range from 17 to 46 in these runs. Agents take another path each time, so expect the same kinds of bugs, not the same list.

**Reports that were not bugs in the app.** These come from the run pages ([LocalSend](runs/localsend-20.md), [AnkiDroid](runs/ankidroid-10.md)), where each report was sorted by hand or by Claude:

| Run | Reports | Not a bug of the app | Why | Distinct issues checked on the screenshots |
|---|---|---|---|---|
| LocalSend, 20 phones | 103 | 4 | the iOS Simulator's keyboard sheet (3), a screenshot taken before the screen changed (1) | 11 of 46 |
| AnkiDroid, 10 phones | 83 | 17 | a permission step that is deliberate in that APK (8), the old system WebView of the Android 10 and 11 emulator images (6), test artefacts flagged by Claude (3) | 5 of 43 |

The issues not checked on the screenshots are as the agents reported them: their false rate is not known.

**Repairs that call a model.** When a kept trace stops on a changed app, `repair` asks the agent for one new action and `ecr repair` accepts it only if the replay then passes with the same checks. On 21 changed LocalSend builds (the [ECR paper](https://doi.org/10.5281/zenodo.24565285)): 21 repair runs, $8.22 of model usage, 25 accepted proposals, all on reworded text. None was accepted when a dialog was added before the target, by design: that needs a new step, so it counts as "explore again". None was accepted when the app's behaviour changed, and no such build ended green. An AI assistant judged the 25 accepted repairs right; no person checked them.

**Environment.** In 133 runs of `agent-testers.yml`, no device job failed. 10 of 155 builds failed (their logs are kept private: some were wrong inputs, some the registry or the runner) and 8 runs needed a second attempt. On 18 December, 10 runs of `replay-check.yml` started at the same minute: 8 recorded and replayed the demo path, 2 never built, because Maven Central answered 429 Too Many Requests to Gradle. Starting many runs at once is itself a cause of failure; one at a time, the 10 earlier runs all passed.

## Not measured yet

- iOS replays: only Android paths are written as traces and replayed.
- A kept trace across app releases over weeks: the series above run on one build at a time.
- Whether two runs find the same bugs: the reports are encrypted and were not compared run to run.
- The total cost of keeping a test suite (writing, running, repairing, sorting false reports), against hand-written Maestro flows kept by a person. The hand baseline of the paper was written by an AI assistant.
- Haiku: cheaper ($0.03 per agent in [cost-2026-12](runs/cost-2026-12.md)), report quality not compared.

## Add a series

Run the same thing several times (for example `-f replay_traces=... -f replay_times=20`, or the same personas twice), add the run ids to a group in `groups` of the data file, then `fetch`, `history` and `render`. Keep the runs that failed.
