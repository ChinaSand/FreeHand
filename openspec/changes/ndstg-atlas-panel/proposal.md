# Proposal

## Why

The side panel's Atlas tab currently replays *file activity* of the open session
(folder lanes over wall-clock time). The desired panel is a different visualization
altogether: an NDSTG v4.0 narrative dynamic spacetime graph — a novel deconstructed
into ticks, scenes and chapters, with typed entities and typed edges whose state
evolves per tick. Replace the file-activity replay with a read-only spacetime-graph
explorer fed by one bounded, real extraction from the opening arc of 《异兽迷城》.

## What Changes

- **BREAKING**: The file-activity Atlas (folder lanes, file touches/edges derived from
  session history, click-a-node-opens-the-file) is removed entirely — its data
  builder, panel, CSS and test go away. No parallel file-activity view remains.
- The `atlas` panel (Alt+3, side-panel tab) becomes a read-only NDSTG explorer:
  chapter/scene navigation, an SVG spatial graph sliced at a tick cursor, tick
  replay (range + Play/Pause), and a node detail area. Tab labels keep the
  "时空图谱" semantics (EN "Spacetime Atlas", ZH "时空图谱").
- A demo project extracted from the real novel text (《异兽迷城》 chapters 1–10)
  ships inside the repo as static frontend data and is labelled in the panel as
  demo data with its real source range. It is not session data and never poses
  as such.
- The panel no longer needs an open session: the demo project is available
  immediately, with or without a conversation selected.

Out of scope: editing/checking/sharding NDSTG data, loading a real project from
disk, incremental or partial loading, graph layout algorithms beyond the recorded
canvas positions plus a deterministic fallback, any new server endpoint, any
model-visible text change, and deconstructing beyond chapter 10.

## Capabilities

### New Capabilities
- `ndstg-atlas-panel`: the read-only NDSTG spacetime-graph explorer in the side
  panel — demo-data provenance, chapter/scene navigation, tick-sliced spatial
  graph, tick replay semantics, node details, legend and empty state.

### Modified Capabilities
<!-- none: no existing spec covers the old file-activity Atlas (openspec/specs/
     only holds web-dev-reload); the replacement is declared in design.md. -->

## Impact

- `src/freehand/web/workbench.js`: old `atlasData` builder and `panels.atlas`
  replaced by NDSTG pure helpers + panel; `atlas` removed from the
  no-session "explain folder" gate.
- `src/freehand/web/ndstg-data.js` (new): the extracted demo project as a static
  script constant; loaded by `index.html` before `workbench.js`. No `server.py`
  change, no new endpoint, no new dependency.
- `src/freehand/web/panels.js`: tab label and panel-visibility rule for `atlas`.
- `src/freehand/web/panels.css`: `.atlas-*` styles replaced by `.ndstg-*` styles.
- `tests/test_web_workbench.py`: file-activity atlas test rewritten against the
  real extraction; `tests/test_web_dev_reload.py` unchanged in behaviour (the new
  `.js` data file rides the existing static serving in both modes).
- No change to `src/freehand/runtime/`, model-visible text, or `CHANGELOG.md`.
