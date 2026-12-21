# Tests of the tool itself

The testers find bugs in your app. These tests check the tool: the scripts the agents use, the files it reads back, and the boundaries of [docs/architecture.md](architecture.md). They are offline and free: no phone, no model, no secret.

```bash
python3 -m unittest discover -s tests -q
```

[Tests CI](../.github/workflows/tests.yml) runs them on every push and pull request, on Python 3.9 (the `python3` of a Mac without Homebrew, where `collect.sh` runs) and 3.13, then compiles every Python script and runs `bash -n` and `shellcheck` on every shell script. [.gitlab-ci.yml](../.gitlab-ci.yml) runs the same checks on GitLab. 421 tests on 18 December 2026 (3 skipped without a real browser).

## By area

| Area | Files | What they check |
|---|---|---|
| Trace and replay (ECR) | `test_ecr_trace`, `test_ecr_replay`, `test_replay_set`, `test_repair`, `test_goal_check` | 101 tests: a tap is named after the element under the finger, typed values stay out of the trace, the compiled flow, replay statuses (`pass`, stopped at step N and why, `bug`, `fixed`), the repair agent's limits |
| Untrusted files | `test_results_pipeline`, `test_dashboard`, `test_android_screen`, `test_merge_screens`, `test_summarize` | archives with a symlink, hardlink, FIFO, device, `..`, backslash or drive path are refused; screen trees with a DOCTYPE, an entity, a NUL or over 5 MB are refused; symlinked screens and notes are never served, loaded or followed on save |
| Secrets | `test_results_pipeline`, `test_setup`, `test_llm_env`, `test_codex_agent` | the runner uploads only ciphertext, another key cannot open it, the AES key and `gh secret set` values never appear on a command line, the log shows the provider's host and never the key |
| Agent sandbox | `test_web`, `test_codex_agent`, `test_llm_env`, `test_android_type`, `test_system_prompt` | the system prompt stays short and every platform passes it, every agent call names its tools, read rules are scoped to the brief's files, Codex gets the same allow-list and a locked-down home, typed text with newlines or shell characters stays literal on the phone |
| Local dashboard | `test_dashboard` | requests to another host and calls without the per-start token are refused, the CSP is set |
| Web platform | `test_web` | each browser command needs the per-run key, so the site under test cannot drive the browser; hosts and subdomains only |
| Personas and matrix | `test_matrix`, `test_color_filter`, `test_a11y` | every persona becomes a valid job, devices and settings are applied, the accessibility checks |
| Build | `test_build_args`, `test_setup` | framework detection, build arguments with quotes, with stand-ins for `flutter` and the other build tools |
| Run status and costs | `test_agent_status`, `test_request_size`, `test_map_stats`, `test_compare` | how a run ended (finished, out of actions, usage limit, refused key, no credit, rate limit, overloaded) without printing what the agent wrote |
| Reports out | `test_summarize`, `test_draft_issues`, `test_notify`, `test_bug_report` | severities and titles escaped, issues drafted in dry-run by default, the webhook gets counts and titles only |
| Repo hygiene | `test_i18n_links`, `test_skill_copy`, `test_gitlab_ci` | every relative link resolves in all 14 languages, the two copies of the skill are identical, the GitLab file runs the same offline checks and reuses the same scripts |

## What they do not cover

- A real emulator, Simulator or model. Those are covered by the paid runs of [docs/runs/](runs/), which are fewer and not repeated in series yet.
- Every Xcode and emulator image combination: see the [support matrix](support.md).
- The workflow's input limit: GitHub accepts at most 25 `workflow_dispatch` inputs and `agent-testers.yml` has 25, so a change that adds one breaks every run while these tests stay green. Check the count by hand in a review.
