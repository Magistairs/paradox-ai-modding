# Stack

## Choice

Inherited from upstream, not chosen here: agent skills in Markdown (`SKILL.md` routers and
`references/`), helper scripts in Python 3.11+ using the standard library only, one Bash
script (`check_compat.sh`), packaged as one plugin for Claude Code and Codex (two manifests,
two marketplaces). No package manager, no build step, no server. The EU5 work adds a skill
and a Python helper inside this stack (anti-pillar: no new plugin, server or package
manager). Any third-party dependency would need upstream's agreement, a pin and a Dependabot
entry (wiki, *Adding a Game*, section 4).

Cannot handle: running the game. Runtime evidence (the mod loads, the event fires, `error.log`
is clean) comes from the user in game.

## Toolchain

Operating systems: Linux (development, runner) and Windows (users). Upstream CI
(`.github/workflows/checks.yml`) runs the Python tests on Ubuntu and Windows, and the shell
suite, ShellCheck and the link check on Ubuntu.

| Command | Value | How it fails |
|---|---|---|
| install | `null` | nothing to install |
| build | `null` | nothing to build |
| test | `python3 .tgma/scripts/run_checks.py` | exits 1 if any check fails |
| headless, capture, serve, play | `null` | a skill has no headless run |

`.tgma/scripts/run_checks.py` is fork-only (never in an upstream PR). It runs, from the root:
`python -m unittest discover -s tests`, `python tests/check_links.py`,
`bash tests/test_check_compat.sh`, and ShellCheck on the two shell scripts when it is on PATH
(not installed on the dev machine: CI runs it).

Machine: Python 3.14 (system), bash, git. A fresh worktree needs nothing else.

Distribution: `claude-plugin`. Both marketplaces point at `plugins/paradox-ai-modding/`;
releases and versions are upstream's call.

## Test strategy

See `tests.md`. Unit tests use `unittest`, discovered from `tests/test_*.py`. A parser
change needs a fixture in `tests/fixtures/`, trimmed from a real dump, with its build and
date. A failure is a non-zero exit.

## Rules for the implementer

- Follow CONTRIBUTING.md: verification discipline, no identifier lists, no paraphrased
  schema, no machine-specific paths, style rules (no em dashes, LF, `SKILL.md` under 500
  lines).
- EU5 evidence is read from `~/paradox-evidence/eu5/<build>/` (see `product.md`, *Evidence
  source*), read-only. Cite file path, build and date for every claim. Never copy a full dump
  or a vanilla file into the repository; fixtures are trimmed to what a test needs. When the
  evidence a ticket needs is missing, stop and say which file the user must copy.
- Python helpers: standard library only, explicit path overrides, a clear error for an
  invalid path, "not found" distinct from "no dump". Model them on `vic3_docs.py` without
  relabelling it.
- Keep the two plugin manifests aligned (description, version). Keep Codex files
  (`agents/openai.yaml`, `.codex-plugin/`) in parity.
- Keep upstream-bound changes free of tgma files, so that an upstream PR can be rebuilt from
  `upstream/main` with a cherry-pick.

## Known pitfalls

- `gh` defaults to the `upstream` remote in this clone unless `gh repo set-default` is set:
  issues and PRs must target `Magistairs/paradox-ai-modding`.
- EU5 files fail to load when the Windows user path holds non-ASCII characters (research,
  section 3).
- Localization files need UTF-8 with BOM in CK3 and Vic3; EU5 must be verified from its own
  files, not assumed.
