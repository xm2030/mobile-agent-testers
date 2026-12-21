# Architecture and trust boundaries

What runs where, what each part can see, and where your secrets and test accounts go. For how to report a way across one of these boundaries, see [SECURITY.md](../SECURITY.md).

## The parts

```
your machine                     GitHub Actions (your repo)                      model API
------------                     --------------------------                      ---------
setup.sh  -- secrets -->         build job: builds the app once per platform
                                 tester jobs, one per persona:
                                   emulator or Simulator (disposable)
                                   Claude Code agent  <------ screenshots, screen tree ---->  Anthropic
                                     tools: screen.py, type.py, adb or gesture.sh             (or your provider)
                                   trace of the taps (Android)
                                   results/ --> encrypted with your public key
collect.sh  <-- encrypted artifacts (kept 14 days)
  decrypts, writes SUMMARY.md
dashboard.py (127.0.0.1 only)
```

1. **Build job.** Checks out your app (with `SOURCE_REPO_TOKEN` for a private repo), builds an APK or a Simulator app with your `BUILD_ARGS`, or downloads a build you point to. The build is passed to the tester jobs as an encrypted artifact, kept 3 days.
2. **Tester jobs.** One runner per persona. Each boots its own emulator or Simulator, applies the persona's settings (language, text size, theme, contrast, location, network), installs the app and starts one Claude Code agent with the brief. The agent sees the screen only through screenshots and the element list that `screen.py` writes.
3. **Results.** Reports, screenshots, traces and logs are encrypted on the runner with your public key (`results_public.pem`) before upload. The public log prints counts and statuses only.
4. **Your machine.** `collect.sh` downloads and decrypts the results with your private key, and writes `SUMMARY.md`. It calls no model unless you set `SUMMARY_GROUPING=1`. The dashboard runs on 127.0.0.1 and reads the decrypted folder.
5. **Replay (Android, optional).** With `replay_path=true`, the agent's path is compiled to a Maestro flow and run again on the same emulator with no model and no model key in the job.

## Trust boundaries

| Part | Treated as | What it may do | What it never gets |
|---|---|---|---|
| The app under test and every page it shows | untrusted | show screens to the agent | your secrets, the runner's shell, the agent's tools |
| The agent (model + Claude Code) | partly trusted: it reads untrusted screens | the tools of its brief: `adb` on its own emulator, `screen.py`, `type.py`, read the brief files, write under `results/` | shell commands outside that list (no `curl`, no `git`), reads outside the brief's files, writes outside `results/` |
| The emulator or Simulator | disposable | run the app, with blocked hosts dropped (`block_hosts`) | anything kept after the job |
| The public log of the run | public | counts, statuses, costs | report text, screenshots, typed values, keys |
| Run artifacts | encrypted | travel from runner to your machine | readable by anyone without your private key |
| Your machine | trusted | decrypt, summarize, open the dashboard | data sent out, unless you turn on grouping or a webhook ([PRIVACY.md](../PRIVACY.md)) |

Details that matter for a review:

- **Secrets.** A replay job without repair gets no model key at all. Secrets reach `openssl`, `gh` and the build on stdin, never on a command line. `REPLAY_PARAMS` and webhook URLs are dropped from the tools' environment during a replay.
- **Test accounts.** Values the agent types (an e-mail, a password) are stored apart from the trace, in `trace.params.json`, encrypted with the rest. For a replay they come from the `REPLAY_PARAMS` secret. Use test accounts only: the agent will type whatever the brief gives it into the app.
- **Prompt injection.** A screen can contain text written to steer the agent. That is why the agent's tools are a fixed allow-list scoped to its own files, and why Codex CLI, when chosen, runs in a sandbox with no network that writes only under `results/`. The worst a hostile screen should achieve is a wrong report, not a command outside the list.
- **Files read back.** Archives, run folders, traces and screen trees are checked before use: no `..`, no absolute path, no symlink, hardlink, FIFO or device; no DOCTYPE or entity in XML; size limits.
- **Local dashboard.** Answers only requests addressed to 127.0.0.1 or localhost, every API call needs a token made at each start, and screenshots are served with a sandbox CSP.

What is **not** isolated: the agent has the full `adb` of its own emulator, so it can change anything on that phone. The emulator is thrown away at the end of the job, which is the boundary there. On a self-hosted runner, the runner itself is yours to isolate.

Each of these points has offline tests: [docs/self-tests.md](self-tests.md).
