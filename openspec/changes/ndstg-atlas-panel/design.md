# Design

## Context

See proposal.md. Current state:

- Old Atlas: `workbench.js` `atlasData(events)` derives file touches/edges from session
  history; `panels.atlas` renders folder lanes + range + play + file list, and clicking a
  node calls `previewFile`. CSS `.atlas-*` in `panels.css`. Registration: section label
  `workbench.js:5`, `Alt+3`, `panels.js` TABS + `shows` rule, `workbench.js` no-session
  `explainFolder` gate. Test `test_atlas_replays_file_activity_over_time`.
- Static serving: `server.py` snapshots `WEB` files (suffixes in `TYPES`: html/js/css/svg)
  at import into `STATIC`; in `FREEHAND_WEB_DEV` mode files are re-read per request and any
  file change flips the reload stamp. There is no `.json` handling; every reply already
  carries `Cache-Control: no-store`.
- No existing spec covers the file-activity Atlas (`openspec/specs/` holds only
  `web-dev-reload`), so this change supersedes that behaviour by declaration here rather
  than by a spec delta.

## Source extraction (real text, chapters 1–10)

The demo project is deconstructed from the real opening arc
(`/home/yusan/projects/example_novel/异兽迷城/contents/chapter{N}_content.txt`,
chapters 1–10: 穿越 / 觉醒者 / 系统出现 / 囚徒困境 / 身份暴露 / 灭口 / 灭口2 /
第一张纸条 / 第二张纸条 / 第三张纸条), not from the pasted schema sample.
The sample supplied only the field *shapes*; no numeric/viz values were copied.

Mapping decisions:

- **Tick = a factual state change** (Chapter/Schema atomic step). 20 ticks cover the arc;
  each tick cites the scene it falls in and lists changed entities/edges. Rationale: per
  NDSTG, a tick is an atom of entity-state change, not a page break.
- **Scene = spatially/temporally unified stretch**, split on space jumps, time breaks or
  participant regrouping. 12 scenes. Examples: the date + night-road attack span two
  locations, so `SC_0002` is marked `spatially_unified: false` (layout still anchored);
  the bedroom test (`SC_0003`) is unified. `temporally_continuous: false` marks dream
  recall (SC_0001), same-building next-morning continuation, and multi-hour waits.
- **Chapter = the source chapter** (1:1 with the novel); `tick_range`/`scene_ids` aggregate.
- **Entities (20)**: 6 characters (高阳 / 李薇薇 / 青灵 / 黄琦 / 王子凯 / 精神病人),
  12 locations, 2 rules. No `item` entity exists in this arc, so none is invented; the
  renderer still supports the shape/type and the legend lists only types present.
- **Edges (17)**: 3 `spatial_topology` (relative direction / distance tier / connectivity
  from the text, e.g. bridge crossing the river, 50 m tailing distance) and 14
  `entity_interaction`. Every `viz_edge` carries color/width/dash in the data.
- **viz fields are deterministic derivations**, never random: `canvas_pos` places
  characters/rules/locations by first-appearance order along a fixed spread; shapes by
  `viz_base.shape` (circle / round_rect / hexagon), else by `entity_type`; colors from the
  current tick's `viz_state.color`, else a per-type fallback.
- **Conservative readings** (noted, not inflated): 青灵's talents are recorded from
  黄警官's Chapter-7 attribution (【金属】20 + 【刀神】32) even though Chapter 3 shows only
  the folding tangdao; 黄琦's Chapter-1 shooting role is recorded with his Chapter-7
  reveal flagged in `optional_layers.generic.epistemic`; 王子凯's late identity is *not*
  asserted (Chapter 10–11 reveal is outside the arc bound); 李薇薇's death tick ends her
  lifespan at 5 (killed in tick 5), so she greys out after it.

## Goals / Non-Goals

Goals: one static demo project browsable immediately (no session needed); tick-sliced
graph; scene navigation; node details; full removal of the old Atlas.

Non-goals: editing/validation/paged loading of NDSTG data, real project files, layout
algorithms, animation beyond the existing play pattern, any server endpoint.

## Decisions

1. **Data ships as a static `.js` script constant, not JSON.**
   `src/freehand/web/ndstg-data.js` sets `window.freehandNdstgDemo`, loaded by
   `index.html` before `workbench.js`. Rationale: it rides the existing `STATIC` snapshot
   and the dev-mode per-request reads + reload stamp with **zero** `server.py` change,
   no `.json` entry in `TYPES`, no cache/CSP surface change, no unauthenticated
   enumerable endpoint. In dev mode, editing the file flips the stamp and reloads the
   page, satisfying "refresh to see changes". Alternative (JSON in `TYPES` + authenticated
   fetch) rejected: new type-table surface + an auth-gated fetch path for one constant
   file. Alternative (inline constant inside `workbench.js`) rejected: the project data is
   ~20 ticks of novel facts; keeping it in its own file keeps the panel code reviewable.
2. **Pure helpers exported for tests, panel stays thin.**
   `ndstgStateAt(entity, tick)` (latest state point ≤ tick within lifespan), `ndstgEdgeAt`,
   `ndstgSceneAt`, `ndstgLayout` (canvas_pos → viewBox, deterministic grid fallback),
   `ndstgVisible` (lifespan filter) are exposed on `freehandWorkbench` alongside the panel,
   mirroring the old `atlasData` test seam. The panel only renders.
3. **Invisible-before-first-state, grey-after-lifespan-end.**
   At cursor tick *t* an entity renders only when a state point ≤ *t* exists; after
   `lifespan_ticks[1]` it renders greyed (class `before` semantics inverted: shown faded,
   not interactive-hidden summary). Edges follow the same rule via their state timeline.
   Chosen over hard-hiding because deaths (李薇薇 at tick 5, 精神病人 at tick 1) are story
   facts the reader should see persist as faded. Spec states this explicitly.
4. **Scene is the default scale; tick is the cursor unit.**
   Selecting a scene slices the graph to its `tick_range` and places the cursor at the
   scene start; the readout shows scene name, `narrative_time.expression`, tick number and
   the tick summary. Dragging the range moves within the whole chapter range by default;
   scene selection re-anchors it.
5. **Old CSS deleted, new `.ndstg-*` namespace.**
   `.atlas-*` rules are removed (not redefined) to avoid carrying file-lane styles into a
   spatial graph; panel classes are `.ndstg-*`. The `atlas` *key* (tab id, Alt+3, panel
   function name) is retained so shortcuts and stored tab preference keep working.
6. **No-session gate removed for `atlas`.**
   The demo project needs no conversation, so `atlas` leaves the `explainFolder` list and
   `panels.js` `shows.atlas` becomes always true. English tab label becomes
   "Spacetime Atlas" (key `atlas` unchanged); Chinese stays "时空图谱".

## Risks / Trade-offs

- [Demo data mistaken for session data] → constant source label in the panel header area
  ("演示数据：《异兽迷城》第1-10章原文解构…") plus the file header comment; the panel never
  calls the session API.
- [Extraction judgement calls disputed] → every fact traces to chapters 1–10 text; the
  mapping notes above state the conservative choices. Correcting a fact = editing
  `ndstg-data.js` (dev reload picks it up).
- [Narrow sidebar crowds the graph] → SVG viewBox 640×400 scales down; labels are
  `canonical_name` only, details live in a list below, not tooltips.
- [`.js` data file counts as a "new static file" for dev tests] → it is inside `TYPES`
  suffix `.js`, so dev copy/serve/stamp behaviour is covered by existing tests; a new
  offline test asserts the served data file contains the label and key ids.

## Migration Plan

Single change, no rollout flags. Rollback = revert the branch commits (old Atlas returns
with `atlasData`). OpenSpec archive after merge is the coordinator's step; this change is
not archived here.
