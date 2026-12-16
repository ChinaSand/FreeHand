# Tasks

## 1. CLI core (src/freehand/ndstg.py + cli.py)

- [x] 1.1 Loader: `.js` window literal (recognized-key selection, decoy-proof, `+`-concat collapsed), single `.json`, directory manifest + shard merge (snapshots/hidden/outside-root excluded with notes) into one Project dict.
- [x] 1.2 `validate`: 21-check invariant table (design.md) with collection normalization and dual-unit counts, PASS only when ran, `--json` one-line, exit 1 on FAIL.
- [x] 1.3 `eval`: carry-forward slice at `--tick` (default max; out-of-range clean error), faded (+malformed-lifespan note) + per-scene participant consistency (null when no locations), text and `--json`.
- [x] 1.4 `audit`: chapter scan (person candidates ≥3 hits minus known names, capped with total; prop hits; rule/event lines; strict UTF-8 per-file errors), `--chapters DIR[:RANGE]`; exit 0/1/2 semantics per design, read-only.
- [x] 1.5 Register `ndstg` subparser group in cli.py mirroring `mcp`; `cmd_ndstg` dispatch. No runtime/ or prompt changes.

## 2. Workflow files (skill, slash commands, AGENTS.md)

- [x] 2.1 `.freehand/skills/ndstg/SKILL.md`: flow / schema table / pitfalls / validation loop.
- [x] 2.2 `.freehand/commands/ndstg-deconstruct.md`, `ndstg-fix.md`, `ndstg-verify.md` with front-matter descriptions and `$ARGUMENTS`.
- [x] 2.3 AGENTS.md appended NDSTG section (≤30 lines, existing rules untouched).

## 3. Tests and OpenSpec

- [x] 3.1 `tests/test_ndstg_tool.py`: shipped-data FAIL/WARN fixtures (spatial endpoint, directions, participant, drift), core PASS invariants, eval slice, audit candidates (family/props/rule/event lines), malformed inputs, `--json` shapes, directory-manifest fixture, CLI dispatch exits.
- [x] 3.2 OpenSpec change `ndstg-mechanism` (proposal/design/spec delta/tasks); `openspec validate ndstg-mechanism --type change`. Not archived.

## 4. Verification and PR

- [x] 4.1 `uv run pyflakes src tests .github/scripts`, `pytest -q tests/test_ndstg_tool.py`, manual CLI runs (validate shipped data; audit chapters 1-10). No full suite.
- [x] 4.2 Commit on this branch, push, open PR (not merged) with hooks snippet and manual-verification commands in the body.
