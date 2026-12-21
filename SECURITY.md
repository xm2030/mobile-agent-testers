# Security policy

## Supported versions

Security fixes go to the latest release only. Update with the steps of [docs/support.md](docs/support.md#updating).

| Version | Security fixes |
|---|---|
| 0.3.x (latest) | yes |
| 0.2.x and older | no |

## Reporting a vulnerability

Please do not open a public issue for a vulnerability.

Report it privately on GitHub: the repository's **Security** tab, then **Report a vulnerability**. Say what an attacker can do, what they need first (a page shown by the app under test, a crafted run archive, a web page open in your browser...), and how to reproduce it. A proof of concept on the [demo app](demo-app/) is the easiest to check.

What to expect:

- an answer within 7 days;
- a fix, or a written reason why it is not one, within 30 days for anything that leaks a secret or runs code outside the agents' allowed tools;
- credit in the CHANGELOG and the advisory, unless you prefer not to be named.

## What counts

The [trust boundaries](docs/architecture.md#trust-boundaries) say what each part may see and do. A vulnerability is a way to cross one of them, for example:

- the app under test, or a page it shows, makes an agent run a command outside its brief's allowed tools, or write outside `results/`;
- a secret (Claude token, API key, `BUILD_ARGS`, `REPLAY_PARAMS`, the artifact passphrase) reaches a public log, an unencrypted artifact or the app under test;
- a run archive, trace or screen tree makes `collect.sh`, `summarize.py`, the dashboard or the replay read or write outside the run's folder;
- a web page in your browser reaches the local dashboard's API.

Out of scope: what the model writes in a report (findings can be wrong, see [docs/failure-modes.md](docs/failure-modes.md)), costs of a run you started, and bugs in the app under test.

## What the tests already check

The offline suite (`python3 -m unittest discover -s tests`, on Python 3.9 and 3.13 on every push) holds about 90 tests on these boundaries: symlinks, hardlinks and `..` in archives and run folders, screen trees with a DOCTYPE or an entity, the dashboard's host check and per-start token, typed text that tries to become a shell command on the phone, the agents' allowed-tool lists, and secrets kept off command lines. [docs/self-tests.md](docs/self-tests.md) lists them by area.
