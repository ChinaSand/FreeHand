# NDSTG graph mechanism: CLI, skill, slash commands, hooks

## Why

The NDSTG demo data (`src/freehand/web/ndstg-data.js`, 10 chapters / 12 scenes /
20 ticks) is hand-maintained JSON-in-JS with no machine check: shipped data carries
a spatial edge ending on a character (`EDGE_SPATIAL_003`), 14 interaction-edge
state points whose `direction` is a name pair (`"QINGLING->GAOYANG"`) instead of
the `directed`/`undirected` enum, five participant listings with no state point
inside the scene range, and location drift (a character's state `location_id`
left in the previous scene's place). Semantic defects (a `factual_summary` that
rewrites the source action, family members with no entity, no `item` entities)
cannot be machine-checked at all and need a chapter-text audit. The panel only
displays the data; nothing validates, slices, or audits it.

## What Changes

- **CLI `freehand ndstg`** (`src/freehand/ndstg.py`, stdlib-only, modeled on the
  `mcp` subparser): `validate <path>` (21 invariant checks, PASS/WARN/FAIL/SKIP
  with ids — PASS only when a check actually ran —, counts in both units
  (check groups and issue lines), exit 1 on any FAIL, `--json` single-line;
  shipped data: 16 PASS / 25 WARN / 15 FAIL), `eval <path> [--tick N]`
  (carry-forward slice: current state point, place, faded per entity, plus
  per-scene participant location consistency; out-of-range tick is a clean
  error), `audit <path> --chapters DIR[:RANGE]` (read-only chapter-text
  candidates: unnamed frequent names, prop-word hits, rule/event lines with
  chapter:line; exit 0 on success, 1 when auditing is impossible, 2 on usage
  errors).
- **Loader abstraction**: a `.js` window assignment (recognized-key selection,
  decoy-proof), a single `.json`, and a project directory (`manifest.json` +
  merged `*.json` outside `snapshots/`/hidden dirs, exclusions noted) all
  load into one Project dict; UI is untouched.
- **Skill** `.freehand/skills/ndstg/SKILL.md` (name `ndstg`): deconstruction
  flow, schema table, known pitfalls, validation loop.
- **Slash commands** `.freehand/commands/ndstg-deconstruct.md`,
  `ndstg-fix.md`, `ndstg-verify.md` driving the skill via bash CLI calls.
- **Hooks snippet** (PR description only, not written to user config): paste-ready
  `config.json` hooks wiring `validate --json` after writes to NDSTG data.
- **AGENTS.md** appends a short NDSTG section (original-text location, data
  layout, validate-before-edit, provenance, tick monotonicity).

Out of scope: `ndstg-data.js` contents (zero diff — shipped defects stay as
validate fixtures), `prompt.md` / tool descriptions, model tools or sub-agents,
`src/freehand/runtime/` (Python 3.9 stdlib surface unchanged), a plugin
framework, `CHANGELOG.md`, archiving this change, and the `ndstg_project/`
data migration itself (loader supports the shape; this change ships no such
directory).

## Capabilities

### New Capabilities
- `ndstg-mechanism`: NDSTG data validation, tick slicing, and chapter-text
  audit behind a bash-reachable CLI, plus the skill/slash-command workflow that
  drives it.

## Impact

- `src/freehand/ndstg.py` (new), `src/freehand/cli.py` (`ndstg` subparser group,
  `cmd_ndstg`), `.freehand/skills/ndstg/SKILL.md`, `.freehand/commands/ndstg-*.md`,
  `AGENTS.md` (appended section), `tests/test_ndstg_tool.py` (new; kept separate
  from `test_ndstg_panel.py`, which retains shipped-JS helper coverage).
- No change to `src/freehand/runtime/`, model-visible prompt/tool text, the web
  panel, or served routes.
