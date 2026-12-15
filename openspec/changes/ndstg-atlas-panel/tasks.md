# Tasks

## 1. Demo data extraction

- [x] 1.1 Deconstruct 《异兽迷城》 chapters 1–10 (real text) into NDSTG v4.0 facts:
  20 ticks, 12 scenes, 10 chapters, 20 entities (character/location/faction_or_rule),
  17 edges (spatial_topology + entity_interaction) in `src/freehand/web/ndstg-data.js`,
  with deterministic canvas_pos/viz colours. Verify: referential-integrity check
  (endpoints, participants, scene ranges, lifespans all resolve).
- [x] 1.2 Load the data file from `index.html` before `workbench.js`; no `server.py`
  change. Verify: page loads with `window.freehandNdstgDemo` populated.

## 2. Panel replacement

- [x] 2.1 Replace `atlasData` + `panels.atlas` in `workbench.js` with NDSTG pure helpers
  (`ndstgStateAt`, `ndstgEdgeAt`, `ndstgSceneAt`, `ndstgLayout`, `ndstgVisible`) and a
  read-only explorer: chapter/scene nav, SVG graph, tick range + Play/Pause + readout,
  node detail (keyboard reachable), legend, source label, empty state.
- [x] 2.2 Replace `.atlas-*` CSS with `.ndstg-*`; update tab labels (`panels.js`,
  `workbench.js` sections) to Spacetime Atlas / 时空图谱； remove the no-session gate for
  `atlas` and set `shows.atlas` always true.

## 3. Tests (offline)

- [x] 3.1 Rewrite `test_atlas_replays_file_activity_over_time` as an NDSTG browser test:
  node/edge counts, cursor drag rewinds readout and fades not-yet-appeared nodes, Play
  returns to full graph, node detail shows canonical_name/status_tag/relation_type,
  source label present, no file preview, no exceptions, no model calls.
- [x] 3.2 Add offline data tests: pure helpers (state-at, lifespan filter, scene slice,
  edge activation, deterministic fallback layout) against the shipped demo data, and
  static-serving checks (data file served in prod snapshot; dev mode serves edits and
  flips the reload stamp; unknown suffix still refused).

## 4. Verification and PR

- [x] 4.1 Run `uv run pyflakes src tests` (no output), affected test files
  (`test_web_workbench.py` NDSTG test + neighbours, `test_web_dev_reload.py`), and
  `openspec validate ndstg-atlas-panel --type change`; record outputs verbatim.
- [x] 4.2 Commit on `ChinaSand/ndstg-atlas`, push, open PR to `ChinaSand/FreeHand`
  (no merge). PR body: summary, OpenSpec change name, test evidence, manual steps.

## Workflow follow-up

- Archive this change after merge (coordinator), then sync specs if desired.
