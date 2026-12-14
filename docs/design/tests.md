# Test strategy

| Kind | Used | Why | Command |
|---|---|---|---|
| Unit | used | Helper parsers and path resolution (`vic3_docs.py`, then `eu5_docs.py`), each against fixtures trimmed from real dumps, with "not found" vs "no dump" cases | `python3 -m unittest discover -s tests` |
| Integration | used | `check_compat.sh` against the two fixture mods; every relative Markdown link resolves | `bash tests/test_check_compat.sh`, `python3 tests/check_links.py` |
| Real use (functional) | not used yet | The *Adding a Game* section 6 table (EU5 sample request, nonexistent identifier, wrong source path, CK3 and Vic3 requests still routed) needs a fresh agent session and the evidence folder; the user runs it before each upstream PR. Automate after M1 if it proves stable | none |
| Captures | not used | The product has no screen | none |
| UI tests | not used | The product has no UI | none |

All used kinds run through `python3 .tgma/scripts/run_checks.py` (`toolchain.test`), on every
PR, by the runner and by upstream CI (`checks.yml`, which also runs ShellCheck).

## When the full suite runs

The suite is offline and takes seconds, so the full suite runs on every PR; there is no
changed-files subset. In-game checks (the mod loads, the event fires, `error.log` is clean)
are the user's, recorded in the PR or ticket before an upstream PR, and are never claimed by
a passing test.
