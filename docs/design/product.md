# Product: EU5 support for paradox-ai-modding

This repository is Magistairs' copy of
[JDeffner/paradox-ai-modding](https://github.com/JDeffner/paradox-ai-modding), worked on with
tgma to add Europa Universalis V. tgma files (`.tgma/`, `docs/design/`, the root `CLAUDE.md`)
stay here. Each piece of EU5 work is rebuilt on a branch from `upstream/main` and offered
upstream as its own PR (permission asked in JDeffner/paradox-ai-modding#5).

**No EU5 work starts before #5 is answered** (decided 2026-12-14): the upstream author may
already have local EU5 work, or want another structure. Every M1 ticket depends on a gate
ticket the user closes once the answer is in, after adapting or closing the M1 tickets.

Other design sources: [CONTRIBUTING.md](../../CONTRIBUTING.md) (verification discipline, what
does not belong), [.tgma/research/modding-landscape.md](../../.tgma/research/modding-landscape.md)
(landscape research, 2026-12-14), and the upstream wiki pages *Adding a Game* and *Architecture*
(summarised under Invariants, since runner agents do not read the wiki).

Current milestone: M1, EU5 events with a dump lookup helper (experimental).

## Design status

| Topic | State | Note |
|---|---|---|
| Pitch | decided | |
| Comparable tools | decided | research doc, section 4 |
| Audience | decided | |
| Interface | decided | |
| Core loop | decided | |
| Main features and trade-off | decided | |
| First use | decided | |
| Pillars and anti-pillars | decided | |
| Final scope | decided | |
| Platforms | decided | |
| First milestone | decided | |
| Test strategy | decided | detailed in `tests.md` (onboarding step `tests`) |

## Pitch

An `eu5-modding` skill for the paradox-ai-modding plugin: Claude Code or Codex writes and
debugs Europa Universalis V mods from the modder's installed build (script_docs dumps and
vanilla files), never from model memory, and says plainly what it could not verify. No AI
modding tool covers EU5 today (research, section 4).

## Comparable tools

See the research doc, section 4. Upstream itself is the closest: CK3 and Vic3 only. tiger has
undocumented EU5 code; CWTools has no EU5 config; the EU5 Modding Co-op digests publish dumps
per patch but no agent workflow.

## Audience

EU5 modders, beginners to experienced, using Claude Code or Codex on Windows (the game's main
platform). Paths must also resolve on Linux (Proton) so the tests run here.

## Interface

The user talks to their agent in their mod project. The skill routes to `references/` and
runs `scripts/eu5_docs.py` (Python standard library only) to look identifiers up in local
dumps. `templates/eu5/` gives the mod project its `AGENTS.md` / `CLAUDE.md` with paths and
build.

## Core loop

- Every minute: the user asks for a change; the agent looks each identifier up in the local
  dumps, reads a vanilla example, writes the script and localization, and runs the static
  checks.
- Every day: the user loads the mod in game, and the agent reads the fresh `error.log`.
- Every patch: the user refreshes the dumps; the helper reports a dump older than the
  installed build.

## Main features and trade-off

1. Identifier lookup in local dumps (`eu5_docs.py`), with "not found" distinct from "no dump".
2. Router plus references for the 6 systems of the final scope, each backed by vanilla
   examples with path and build.
3. A mod-project template.

Trade-off: evidence first. Answers are slower and sometimes say "unverified" instead of
guessing, and coverage grows only as fast as evidence is collected from a real install.

## First use

Install the plugin, copy `templates/eu5/` into the mod project and fill its paths and build,
then ask for a small event. The skill checks that the dumps exist and are fresh before writing
any script.

## Pillars and anti-pillars

Pillars, each checkable:
1. **No invented identifier.** Every EU5 identifier the skill outputs is found in local
   evidence, cited with its build. A prompt naming a nonexistent identifier gets "not found",
   never a guess.
2. **Upstream-mergeable.** Each PR passes upstream's checks (`checks.yml`) and the
   *Adding a Game* section 6 table (EU5 request, nonexistent identifier, wrong source path,
   CK3 and Vic3 requests still routed to their own skills).
3. **Silent failures named.** Each documented trap (ignored file, wrong encoding, path with
   non-ASCII characters) cites the evidence that shows it.

Anti-pillars:
- No identifier catalogs or paraphrased schema (CONTRIBUTING).
- No CK3 or Vic3 rule carried over to EU5 without EU5 evidence.
- No new plugin, server or package manager: one more skill in the existing plugin.

## Final scope

- One `eu5-modding` skill covering 6 systems: setup and `.metadata/metadata.json`, events,
  decisions/actions, modifiers, on_actions, localization.
- `eu5_docs.py` dump lookup helper, with fixtures trimmed from real EU5 dumps and unit tests.
- `templates/eu5/` (`AGENTS.md`, `CLAUDE.md` importing it).
- Manifests, marketplaces and README row updated; an EU5 setup page for the upstream wiki.
- Codex parity kept: both manifests and `agents/openai.yaml` where upstream has them.

Beyond the scope: an EU5 GUI skill, map modding, pxtk EU5 support, patch-migration tooling,
an EU5 playtest/crash skill. Each comes back as its own decision once the core skill is merged
upstream.

## Platforms

Claude Code and Codex, used on Windows. Development and tests on Linux. Offline CI on Ubuntu and
Windows (upstream's `checks.yml`).

## Evidence source

EU5 is not installed on the development machine. The user copies the evidence from their
Windows install by shared drive or scp to `~/paradox-evidence/eu5/<build>/`:
`docs/` (the script_docs dump), `game/` (only the vanilla folders a ticket needs) and
`BUILD.txt` (game version and dump date). This folder is read-only for agents and never
committed: the repository is public, and upstream forbids full game data and proprietary dumps.
Only small trimmed fixtures (as `tests/fixtures/docs/` does for Vic3) are committed, with their
provenance. A ticket that needs evidence the folder does not hold is blocked with a request to
the user, not guessed.

## First milestone

**M1: EU5 events with a dump lookup helper (experimental).** Proves pillar 1.

In: `eu5-modding` router; `environment`, `setup`, `scripting`, `localization` and `validation`
references; `eu5_docs.py` with fixtures and tests; `templates/eu5/`; one sample mod (an event
with its normal entry point and localization); manifests and README.
Out: the other systems of the final scope, the wiki page.

Exit criteria:
- `eu5_docs.py` parses every dump grammar present in the user's build, each with a fixture
  from a real dump and a passing unit test.
- Asked for a nonexistent identifier, the helper and the skill answer "not found" (test).
- Upstream's three checks pass on Ubuntu and Windows.
- The user loads the sample mod in game: the event fires from its entry point, its
  localization shows, and `error.log` has no new entry from the mod (yes/no, by the human).
  Until then the skill is labelled experimental.

## Test strategy

Offline unit tests and fixtures, as upstream does; runtime verification in game by the human
only. Details in `tests.md`.

## Invariants

- Source precedence for EU5 is set from evidence, like the CK3 and Vic3 rows in CONTRIBUTING:
  until measured, dumps outrank vanilla files, which outrank the wiki and this repo.
- `SKILL.md` under 500 lines; references one level deep, with a table of contents past 100
  lines; no em dashes; LF line endings.
- Every technical claim names the file, build and date it was verified against.
- An upstream PR is built from `upstream/main` and carries no tgma file.

## Non-goals

- Competing with upstream or pxtk: this fork exists to contribute.
- Driving the game: the agent cannot run EU5; runtime evidence comes from the user.

## Trade-offs

- Evidence by hand transfer: no automated freshness, but nothing proprietary goes public.
- Waiting for #5 before any EU5 work: no progress meanwhile, but no duplicate of work the
  upstream author may already have, and no rework if they want another structure.
