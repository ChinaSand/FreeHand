# Reshape the NDSTG atlas panel to the FCS dynamic spacetime-graph UI

## Why

The shipped NDSTG panel (from `ndstg-atlas-panel`) mounts the full chapter/scene
button list above the graph, scatters nodes at their authored `canvas_pos` with no
sense of place, draws straight unlabelled edges, and offers only a bare range slider.
In the narrow side panel the first screenful is buttons, not the graph, and replaying
a tick never shows *where* anyone is. The FCS dynamic spacetime graph
(FancyCreativesStudio `WorkflowCanvas` + `UnifiedTimelinePanel`) is the reference
product for this exact visualization; align the panel to its semantics, adapted to
FreeHand's 340px drawer: location anchors as a permanent sandbox, characters clustered
around their current location anchor and migrating with the tick, a focus-subgraph
frame, three edge classes with labels, lightweight pan/zoom, a transport bar and a
scene rail.

## What Changes

- **Location sandbox**: location entities are permanent anchors — once they have
  appeared (any state point at or before the cursor) they stay rendered at their
  `viz_base.canvas_pos` forever, never hidden by tick. Character/rule nodes cluster
  around the anchor named by their current state point's `location_id` (focus-scene
  members on an arc above the anchor, others on an outer ring) and migrate when the
  tick moves them to another place. Entities without a usable `location_id` hang on
  the current scene's primary-location anchor outer ring.
- **Focus subgraph frame**: bounding box of the current scene's focus group
  (primary-location anchor + entities whose current state is at that location or who
  participate in the scene; edge geometry is not in the box), drawn as a dashed frame with a title
  "焦点子图 · 第X章 SNN · 场景名", a mono "Tick n/total" chip, and a 2px progress bar
  for tick-in-scene progress. Fit centres the frame in the viewport.
- **Three edge classes**: `spatial_topology` location↔location quadratic arcs with
  small arrowheads, highlighted when the current scene's primary location is an
  endpoint, mid-point pill with the `relative_direction` fragment on long arcs;
  per-entity belonging edges (dashed, flow-animated in focus, pill label on
  focus/hover/select); `entity_interaction` quadratic curves with arrowheads in
  `viz_edge.color`, mid-point relation pill in focus/hover. All edges carry a wide
  transparent hit path; clicking an interaction edge jumps to its scene start and
  selects its source; clicking a belonging edge selects the entity; spatial edges
  select their target location.
- **Lightweight canvas interaction**: drag to pan (grab/grabbing), wheel zoom
  0.4–2.0 around the pointer, zoom controls (− / percent / + / fit) at the canvas
  corner. Node positions stay read-only (no dragging nodes to edit the layout).
  Below zoom 0.75 secondary SVG text labels hide; selected/focus labels remain.
- **Transport bar**: Play/Pause (accented while playing), back-to-start, previous
  scene, next scene, 1-tick range, mono tabular readout "SNN · Tick n/total".
  Previous/next scene jump to the scene's first tick inside the existing scene-bound
  clamp; back-to-start clears the bound and returns to the first tick.
- **Scene rail**: horizontally scrolling two-row columns (scene cell: chapter number + tick
  range + truncated title; location cell: primary location with colour dot), current
  column highlighted with a vertical playhead at tick-in-scene progress, click jumps
  to the scene start. No label column (narrow drawer). Participants in the merged
  state block become clickable chips (no entity track).
- **Information hierarchy**: mount order becomes source line, transport bar, canvas
  (with focus frame), one-line legend under the canvas, scene rail, merged
  current-state block (scene title + meta line + tick summary + participant chips),
  node detail, collapsed-by-default entity list. First screenful shows transport +
  focus subgraph + current scene name on a tall-enough drawer; shorter drawers
  scroll (see design known limitations). Full chapter button list is gone; chapter
  context lives in the rail columns and the focus-frame title.
- **Node forms**: characters as avatar pill (coloured initial disc + name + status
  small text, ≥28px tall), locations as anchor cards (existing `pin` icon + name,
  ≥48px), rules keep hexagon with a text label. Pill names are part of the node
  (no separate label pass; residual pill/card overlaps at fit zoom are documented
  in design.md known limitations); SVG text labels only for rules.

Out of scope: `ndstg-data.js` contents/schema, `server.py`/endpoints/token/dev logic,
editing node positions or persisting layout (FCS drag-to-move + localStorage), the
entity track of the FCS three-track table, cross-chapter migration edges (single
instance model — position migration is the equivalent expression), narrative signal
lanes (data has none), model-visible text, archiving this change.

## Capabilities

### Modified Capabilities
- `ndstg-atlas-panel`: layout/presentation requirements change (location anchors
  persist, cluster-and-migrate placement, focus frame, three edge classes, pan/zoom,
  transport bar, scene rail, node forms, mount order). Data semantics of the pure
  helpers (`ndstgStateAt`/`ndstgEdgeAt`/`ndstgSceneAt`/`ndstgVisible`) are unchanged;
  `ndstgLayout` stays the recorded-position source for anchors.

## Impact

- `src/freehand/web/workbench.js`: `panels.atlas` rebuilt (sandbox layout helper
  `ndstgClusterLayout`, focus-box helper `ndstgFocusBox`, transport, rail, pan/zoom);
  exported for tests alongside the existing helpers.
- `src/freehand/web/panels.css`: `.ndstg-*` block rewritten (4px spacing grid, theme
  tokens only besides data viz colours).
- `tests/test_web_workbench.py`: NDSTG browser test updated to the new structure;
  `tests/test_ndstg_panel.py`: new pure-function tests for cluster layout and focus
  box. `tests/test_web_dev_reload.py` unchanged.
- No change to `src/freehand/runtime/`, model-visible text, or `CHANGELOG.md`.
