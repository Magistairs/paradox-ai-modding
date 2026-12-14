# Paradox modding landscape (research, 2026-12-14)

Input for the definition and market steps of onboarding. Every claim has a source; "unverified"
marks what could not be checked. Wikis (paradoxwikis.com) block automated fetches for CK3 and
Vic3 modding pages, so some facts come from secondary sources.

## 1. Why LLMs fail here

- Script vocabulary (effects, triggers, scopes, modifiers, on_actions) changes with each patch.
  The EU5 co-op keeps a per-patch digest of doc diffs (1.0.0 to 1.4.10 in a year):
  https://github.com/Europa-Universalis-5-Modding-Co-op/modding-digests
- Wikis lag: the Vic3 console page is flagged "Potentially outdated / Unknown version"
  (https://vic3.paradoxwikis.com/Console_commands). Modders call `script_docs` "by far the best
  documentation" (https://forum.paradoxplaza.com/forum/threads/musing-after-having-created-a-mod.1556485).
- Validators lag too: tiger v1.19.0 (2026-06-06) targets CK3 1.19.0 and Vic3 1.13.8, while CK3
  is at 1.20.1.x "Crozier" (released 2026-09-30); main has unreleased 1.20.1.1 work
  (https://github.com/amtep/tiger/releases, https://patchbot.io/games/crusader-kings-iii/articles/1867-update-12012).
- The default failure mode is **silent**: a wrong encoding, folder typo or unbalanced brace
  makes the game ignore the file without error (paradox-ai-modding vic3 skill, see 4).

**Consequence:** the plugin must never answer from model memory for vocabulary. Ground truth is,
in order: vanilla game files of the installed build > the build's own dumps > schema docs >
validators > wikis.

## 2. Ground truth the game produces locally

All three games share the Jomini/Clausewitz tooling.

| Source | How | Where | Notes |
|---|---|---|---|
| `script_docs` | console, needs `-debug_mode` | `Documents/Paradox Interactive/<Game>/docs/` (Vic3, EU5); CK3: `logs/` per one community source, unverified | `effects.log`, `triggers.log`, `modifiers.log`, `event_scopes.log`, `event_targets.log`, `on_actions.log`, `custom_localization.log` (EU5 file list in the digests repo `current_docs/`) |
| `dump_data_types` | console | `logs/data_types/` | `data_types_common/gui/script/uncategorized/internalclausewitzgui.txt`: GUI/loc data functions |
| `error.log` | always | `Documents/Paradox Interactive/<Game>/logs/` | file + line of script errors; `-debug_mode` adds a button to open it (EU5) |
| `debug.log`, `game.log`, `database_conflicts.log` | always | same `logs/` | conflicts = overrides between mods/vanilla (Vic3 skill); a Vic3 1.12.1 bug once broke debug.log (forum thread 1626337) |
| Schema docs in game files | shipped | Vic3: 91 `*.md` next to the folders they document; CK3: `_*.info` files | can be wrong: vanilla file wins (paradox-ai-modding vic3 skill) |
| Vanilla script | shipped | `<steam>/steamapps/common/<Game>/game/` | the best examples |
| Event / logging effects | script | `debug_log`, `debug_log_scopes`, `log` | write to game/debug log with file:line (forum threads 1564821, 955585) |
| Console run-time checks | console | | `event <id> [target]`, `reload`, `Print.EventDebug` + `Debug.Events`, `ScriptProfiling.Dump`, `validate_pops`, CSV dumps (Vic3) |
| Hot reload | `-debug_mode` | | file watcher reloads changed mod files; not `on_action` (EU5) |

Sources: https://eu5.paradoxwikis.com/Modding (edited 2026-03-20),
https://vic3.paradoxwikis.com/Console_commands (edited 2026-09-15),
https://forum.paradoxplaza.com/forum/developer-diary/victoria-3-dev-diary-120-modding-features-in-1-7.1685347,
https://commands.gg/ck3/script-docs.

**Constraint:** dumps need a human to start the game with `-debug_mode` and type the console
commands; the plugin cannot drive the game. It can only ask for a refresh, detect a stale dump
(older than the installed build) and read what exists. Console is blocked in Ironman.

## 3. Mod structure per game

| | CK3 | Vic3 | EU5 |
|---|---|---|---|
| Descriptor | `descriptor.mod` (+ `.mod` in `mod/`) | `.metadata/metadata.json` | `.metadata/metadata.json` (required, can be bare) |
| Mod root | `Documents/Paradox Interactive/Crusader Kings III/mod` | `.../Victoria 3/mod` | `.../Europa Universalis V/mod` |
| Layout | mirrors `game/` (`common/`, `events/`, `localization/`, `gfx/`, `gui/`) | same | top level `in_game/`, `main_menu/`, `loading_screen/`, then `common/`, `localization/`... |
| Localization | `*_l_english.yml`, UTF-8 **with BOM** | same | same (lowercase L) |
| Overrides | same file name replaces vanilla; per-key last-loaded wins | same | same; alphabetical file order beats launcher order for per-key |

CK3 descriptor format: from the paradox-ai-modding skills, unverified on the wiki (fetch blocked).
EU5: non-ASCII characters in the Windows user path stop files from loading.

## 4. Existing tools and competitors

| Project | What | Games | State |
|---|---|---|---|
| **JDeffner/paradox-ai-modding** | Claude Code + Codex plugin: 9 skills (8 CK3, 1 Vic3), local MCP `pxtk` (21 tools: lookup, validation, guarded edits, loc, playsets, migration previews), dump lookup script, tiger, log-driven debugging | CK3, Vic3 (no EU5) | 3★, pushed 2026-12-05, no release, Node 22 + pnpm |
| JDeffner/paradox-modding-toolkit | VS Code extension, language server, tiger integration | CK3 (Vic3/EU5 beta) | 22★, pushed 2026-12-05 |
| amtep/tiger | static validator, `--json`, `--suppress baseline.json`, GPL-3.0 | CK3, Vic3, Imperator; `eu5-tiger/` in code, undocumented | 109★, release lag weeks after patches |
| CWTools (+ `cwtools-vic3-config`, `cwtools-ck3-config`) | VS Code validation from `.cwt` rules | Vic3 config active (2026-11), CK3 config stale (2023), no EU5 config | preview |
| EU5 modding-digests | `script_docs` + `data_types` dumps per patch, diff scripts | EU5 | 15★, pushed 2026-12-09 |
| trotsky1997 victoria3-mod-dev | single Claude skill | Vic3 | unverified |
| xTiger (9mirx0r) | tiger fork + MCP for CK3 1.20 | CK3 | unverified |
| ZoraZora59/victoria-3-mod | Chinese repo wrapping a community Clausewitz MCP | Vic3 | unverified |

**Too close check:** paradox-ai-modding already does "ground truth from the installed build +
tiger + logs" for CK3 and Vic3. Possible differences for Jomini Smith, to decide in definition:
1. EU5 from day one (no AI tool covers it; no CWTools config; tiger undocumented).
2. Starts from a **natural-language mod description** and owns the **mod design** (which
   systems, which hooks/on_actions, compatibility strategy), not only the scripting.
3. Deterministic scripts do the heavy lifting (index of dumps + vanilla, staleness check,
   vocabulary gate, diff after a patch) instead of long skill prose; no Node/MCP dependency.
4. Patch migration as a first-class loop: dump diff between builds -> list of broken
   identifiers in the user's mod.
5. Run-time verification loop: script the test (`debug_log` probes, `event` commands to type),
   then read `error.log`/`game.log` back.

## 5. Open questions for the definition

- Which game first (EU5 is the gap; CK3 has the largest modding base; Vic3 has the best docs).
- Ship or not a bundled snapshot of dumps (licence: dumps are Paradox output; the digests repo
  publishes them, legal status unverified) vs. local-only.
- Depend on tiger (GPL-3.0 binary, user-installed) or not.
- Windows-first paths (Documents redirection, OneDrive) and Linux/Proton paths.
