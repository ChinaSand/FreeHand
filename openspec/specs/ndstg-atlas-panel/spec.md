# ndstg-atlas-panel Specification

## Purpose

The side panel's `atlas` tab is a read-only NDSTG v4.0 narrative spacetime-graph
explorer. It browses one bounded demo project extracted from the real opening arc of
《异兽迷城》 (chapters 1–10) along three scales — Chapter > Scene > Tick — over a
spatial SVG graph of typed entities and edges. It replaces the former file-activity
Atlas (folder lanes derived from session history), which this change removes entirely.

## Requirements

### Requirement: Demo project is always available and labelled

The panel SHALL show the built-in demo project without requiring an open session and
without new server endpoints. The source label "演示数据：《异兽迷城》第1-10章原文解构"
(or its English equivalent) SHALL be visible whenever the graph is shown, so the data is
never mistaken for session data.

#### Scenario: Opened with no session
- **WHEN** the person opens the atlas tab with no conversation selected
- **THEN** the spacetime graph, controls and source label are shown (no empty-session explanation)

#### Scenario: Static delivery only
- **WHEN** the panel loads
- **THEN** no new unauthenticated enumerable endpoint is consulted for graph data

### Requirement: Chapter and scene navigation bounds the cursor

Navigation SHALL be expressed by the scene rail (columns carry every source
chapter's number), the transport prev/next buttons and the focus-frame title —
not by a flat chapter list. A scene's source chapters SHALL resolve from
`scene.source_chapters` (silently authoritative provenance; `chapter.scene_ids`
is a tick-containment partition and its divergence from provenance SHALL be
displayed silently — no mismatch note, no union), falling back to
`chapter.scene_ids` membership only when no valid source numbers remain
(unknown numbers yield no chapters). Invalid raw `source_chapters` values
(non-integer, ≤0, or without a chapter object), scenes resolving to no
chapters, orphan chapters, and invalid chapter `tick_range` SHALL be named
once in the mount-time skipped note. Selecting a scene SHALL
bound the tick cursor to that scene's `tick_range` at the scene start. The
merged state block SHALL show the scene title, chapter label(s) with titles,
each source chapter's own `tick_range` (labelled by chapter, never presented
as the scene's range), spacetime-unity markers from the scene's top-level
`spatially_unified`/`temporally_continuous` booleans (true → unified wording,
false → antonym wording, missing → segment omitted),
`narrative_time.expression`, primary location, the scene's `factual_summary`
as the main text with the tick's `summary` as a secondary `Tick N · …` row,
and participant chips. Chapter titles are the records' Chinese titles in both
languages (English mode shows e.g. `Ch.5 身份暴露`; no translations invented).
Visibility follows lifespan/state carry-forward, except location anchors
which persist once appeared (see the sandbox requirement).

#### Scenario: Scene selected
- **WHEN** the person selects scene SC_0006 （殡仪馆茶水间摊牌， ticks 10–11)
- **THEN** the cursor sits at tick 10 and cannot leave ticks 10–11 by dragging or playing, the readout names the scene (`SC_0006 · Tick 10/20`) and the meta line shows its narrative-time expression, and the non-faded edges are exactly those with a state at or before tick 10 whose endpoints are both alive (EDGE_INT_003/004/005/007); 李薇薇 (dead at tick 5) renders faded

#### Scenario: Chapter listing
- **WHEN** the panel is opened
- **THEN** the rail lists 12 scene columns (one per scene), each header carrying its source chapter number(s) (range form when contiguous); chapter titles appear in the state-block meta, the focus-frame title and the header tooltip — there is no flat chapter list

#### Scenario: Multi-chapter scene names every source chapter
- **WHEN** the cursor is inside SC_0012 (source_chapters [9,10])
- **THEN** the rail header reads `SC_0012 · Ch.9–10`, the focus-frame title names 第9–10章 (or Ch.9–10 in English), the state-block meta contains CH_0010's title 第三张纸条， and no skipped note reports the provenance/partition divergence (SC_0003/SC_0006/SC_0010 are clean on shipped data)

#### Scenario: Factual summary is scene-stable, tick line follows the cursor
- **WHEN** the cursor moves between ticks 10 and 11 (both inside SC_0006)
- **THEN** the state block's main paragraph is SC_0006's `factual_summary` at both ticks, and only the secondary row changes, prefixed `Tick 10 ·` / `Tick 11 ·` with that tick's `summary`

#### Scenario: Unity markers are three-state
- **WHEN** the cursor is inside SC_0002 (spatially_unified=false, temporally_continuous=true)
- **THEN** the meta line shows the antonym for space （跨地点 / "Across places") and the unified wording for time （时间连续 / "Continuous time"); a scene lacking either field omits only that segment

#### Scenario: Chapter range is not scene range
- **WHEN** the cursor is inside SC_0006
- **THEN** the meta line lists `Ch.5 T9-11` and `Ch.6 T12-13` (each chapter's own `tick_range`, chapter-labelled) while the rail range row still shows the scene's `T10-11`

### Requirement: Tick cursor replays entity and edge state

A range cursor plus Play/Pause SHALL move through ticks `min..max` of the data
(no hardcoded 1). At cursor tick *t*: an entity SHALL render normally only when
a state point at or before *t* exists within its `lifespan_ticks`; after its
lifespan ends it SHALL render faded (ghost treatment), not removed — except
locations, which persist as anchors. The readout SHALL show the scene short id,
the tick number over the total, the merged state block SHALL show the current
scene's `factual_summary` as its main text and the current tick's `summary`
as a secondary `Tick N · …` row (tick summary alone when no scene contains the
cursor).

#### Scenario: Before first appearance
- **WHEN** the cursor is at tick 1
- **THEN** only entities with a tick-1 state point （高阳， 精神病人， 夜路） are non-faded, and no other location anchor is shown yet

#### Scenario: After a death
- **WHEN** the cursor is past tick 5
- **THEN** 李薇薇 renders faded with her tick-5 death state (lifespan ends at tick 5, which is also her last state point)

#### Scenario: Play advances then stops at the end
- **WHEN** Play is pressed
- **THEN** the cursor advances through ticks and stops, with the button back to Play, at the last tick (or the bound scene's last tick)

### Requirement: Spatial graph renders recorded layout deterministically

Anchors SHALL be placed from `viz_base.canvas_pos` normalized into the world
viewBox; non-location nodes SHALL be clustered around anchors as specified above
(deterministic, never random — replacing personal fixed positions). Node form
SHALL follow kind: locations as anchor cards, characters as avatar pills
(coloured initial + name + status), rules as hexagons with a text label; node
colour SHALL follow the current tick's `viz_state.color` with a per-type fallback.
`spatial_topology` and `entity_interaction` edges SHALL be distinguishable
(dash/colour) and covered by the one-line legend under the canvas, which SHALL
also note that rules without a location hang on the primary anchor.

#### Scenario: Recorded positions honoured
- **WHEN** the graph renders at any tick
- **THEN** 青扬大桥东桥头 (canvas x 0.90) sits right of 殡仪馆茶水间 (x 0.68)

#### Scenario: Fallback is deterministic
- **WHEN** an entity without `canvas_pos` is rendered twice
- **THEN** it lands at the same coordinates both times

### Requirement: Node details are read-only and keyboard reachable

Activating a node or its list row SHALL open a detail area (never a file preview) showing
`canonical_name`, aliases, `entity_type`, the current state point's `change_summary`,
`type_attrs`, `custom_attrs`, its scene/location, related edges (peer name +
`relation_type` + detail), and any `optional_layers` entries actually present. Nodes and
rows SHALL be focusable; Enter/Space SHALL open; Escape SHALL close the detail.

#### Scenario: Character detail
- **WHEN** the person activates 高阳 at tick 5
- **THEN** the detail shows the 觉醒者 status tag, the system-activation summary, `custom_attrs.luck_points` = 3, aliases, type attributes, scene/location, and the 李薇薇→高阳 襲击 edge (absent before tick 4)

#### Scenario: Advanced layers only when present
- **WHEN** the person opens a node whose current state has no `optional_layers`
- **THEN** no advanced-layer section renders (and nothing errors); 精神病人 at tick 1 shows its `generic.epistemic` entry

### Requirement: Legend covers only present types; empty state is explicit

The legend (one small line under the canvas) SHALL list only entity types and
edge categories actually present in the data (character, location,
faction_or_rule, and item when prop entities are present; spatial_topology,
entity_interaction, plus the belonging edge and the rule-anchor note). With
no data at all, the panel SHALL show an explicit empty state instead of a
blank graph.

#### Scenario: Legend matches data
- **WHEN** the panel renders the demo project
- **THEN** the legend names character/location/faction_or_rule/item and both edge categories

#### Scenario: Empty project
- **WHEN** the project data is empty
- **THEN** an empty-state message replaces the graph

### Requirement: Old file-activity Atlas is fully replaced

The former behaviour (folder lanes, file touches/edges from session history, click a
node to open the file, file list, `.atlas-*` lane styles, and its test) SHALL NOT remain.
The `atlas` key, Alt+3 shortcut and side-panel tab SHALL remain, labelled with
spacetime-graph semantics (EN "Spacetime Atlas", ZH "时空图谱").

#### Scenario: No file semantics remain
- **WHEN** the panel is open and a node is activated
- **THEN** no file preview opens and no file paths/handles are shown

### Requirement: Location sandbox with clustering and migration

Location entities SHALL be permanent anchors once appeared (any state
point at or before the cursor) at their recorded `canvas_pos`
remapped into the world (anchor centre unclamped), never faded.
Non-locations cluster around their current state's `location_id`
anchor (primary location when unusable) and migrate on tick change.
Placement SHALL be deterministic.

#### Scenario: Anchor persists after its scene passes

- **WHEN** the cursor moves past an early scene's tick range to a later
  tick
- **THEN** that location still renders as an anchor card at its recorded
  position, unfaded

#### Scenario: Node migrates with its location

- **WHEN** the cursor moves from a tick where an entity's state names
  the first of two locations to a tick where it names the second
- **THEN** the entity's node sits beside the first anchor at the first
  tick and beside the second anchor at the second tick, not at one
  fixed personal position

#### Scenario: Deterministic layout

- **WHEN** the cluster layout is computed twice for the same tick
- **THEN** every entity's coordinates are identical

### Requirement: Focus subgraph frame

The panel SHALL draw a dashed frame around the current scene's focus group
(primary-location anchor, entities at that anchor or participating in the scene),
computed as the bounding box of the focus-group nodes (per-kind half-extents:
location 92×34, character 76×24, rule 24×28) plus 16px padding; edge geometry
is not included in the box. The frame SHALL carry a title naming all of the
scene's source chapters (range form for contiguous numbers, titles joined by
`/`), scene short id and scene title ("焦点子图 · 第X–Y章 SNN · 场景名" or its
English equivalent "Focus subgraph · Ch.X–Y SNN · Scene name"), a mono
"Tick n/total" chip, and a 2px progress bar
showing tick-in-scene progress. `ndstgFocusBox` SHALL return the full list as
`chapters` while keeping `chapter` as the first source chapter for existing
callers. Progress SHALL be `(tick − start) / (end − start)` clamped [0,1]
(single-tick scene: 1). Fitting the view SHALL centre this frame in the canvas
without overflowing it.

#### Scenario: Frame follows the scene
- **WHEN** the cursor enters scene SC_0006 at tick 10
- **THEN** a frame titled with SC_0006 and its scene name encloses 殡仪馆茶水间 and the entities at that anchor, with progress at the scene start

#### Scenario: Frame title names both chapters of SC_0012
- **WHEN** the cursor is inside SC_0012
- **THEN** the frame title contains `Ch.9–10` (English) or `第9–10章` (Chinese)

### Requirement: Three edge classes with pills and hit areas

Edges SHALL render as: (a) `spatial_topology` quadratic arcs between anchors with
arrowheads, highlighted when the current scene's primary location is an endpoint,
and a perpendicularly offset mid-arc pill with the state's `relative_direction`
when the arc exceeds 180 world units; (b) one belonging edge per non-location entity from its anchor
to the entity, dashed, with flow animation while in focus and a pill at ~65%
along the arc
(location name / status) on focus, hover or selection; (c) `entity_interaction`
quadratic curves with arrowheads in `viz_edge.color` and a mid-arc relation-type
pill while in focus or hovered. Every edge SHALL have a transparent wide hit
path: clicking an interaction edge SHALL jump to its scene's first tick and
select its source entity; clicking a belonging edge SHALL select the entity;
clicking a spatial edge SHALL select its target location. Edge relation text
SHALL appear only on the edge pill, never beside nodes.

#### Scenario: Interaction edge click jumps
- **WHEN** the person clicks EDGE_INT_005's hit path at tick 20
- **THEN** the cursor moves to SC_0006's first tick (10) and 青灵 (its source) is selected

#### Scenario: Long spatial arc labelled
- **WHEN** a spatial_topology arc longer than 180 units is visible
- **THEN** its mid-point pill shows the `relative_direction` fragment from its current state

### Requirement: Lightweight pan and zoom

The canvas SHALL support pointer-drag panning (grab/grabbing cursors), wheel
zoom between 0.4 and 2.0 around the pointer, and corner controls (−, percentage,
+, fit) with tabular numbers. Node positions SHALL NOT be draggable or editable.
At zoom below 0.75, secondary SVG text labels SHALL hide while selected and
focus labels remain. Keyboard behaviour SHALL be preserved: Tab reaches nodes,
Enter/Space opens detail, Escape closes it.

#### Scenario: Zoom controls
- **WHEN** the person clicks “+” repeatedly
- **THEN** the canvas scales up to at most 200% and the percentage readout follows

### Requirement: Transport bar

Below/above the canvas the panel SHALL show a transport bar: Play/Pause (accented
while playing), back-to-start, previous scene, next scene, a 1-tick range, and a
mono tabular readout "SNN · Tick n/total". Previous/next scene SHALL jump to the
adjacent scene's first tick under the scene-bound clamp; back-to-start SHALL
clear the bound and return to the first tick; dragging the range beyond the bound
scene SHALL still clamp inside it.

#### Scenario: Next scene from a bound cursor
- **WHEN** the bound scene is SC_0006 at tick 10 and the person presses next scene
- **THEN** the cursor sits at SC_0007's first tick (12), bound to SC_0007

### Requirement: Scene rail and participant chips

A horizontally scrolling scene rail SHALL list every scene as a column
(minmax 132px): scene cell (scene id + every source chapter's number — range
form when contiguous — tick range "T{a}-{b}" + truncated title; the scene-id
header span carries the full chapter label with titles in its `title`
attribute whenever the label is non-empty) and location cell
(primary location with colour dot). The header SHALL clip inside the 132px
column (ellipsis) rather than overflow it. The current scene's column SHALL be
highlighted with a vertical playhead at tick-in-scene progress; clicking a
column SHALL jump to that scene's first tick. The merged current-state block
SHALL show participant chips that select the participant's detail when clicked.
No separate chapter button list SHALL be rendered.

#### Scenario: Rail click bounds the cursor
- **WHEN** the person clicks the SC_0006 column
- **THEN** the cursor sits at tick 10 and cannot leave 10–11 by dragging or playing

#### Scenario: Rail header shows all source chapters without overflow
- **WHEN** the panel renders at drawer width
- **THEN** the SC_0012 header reads `SC_0012 · Ch.9–10` inside its 132px column (text clipped, not overflowing), its header span title is `Ch.9–10 第二张纸条/第三张纸条 · SC_0012`, and its range row title is `Ch.9–10 第二张纸条/第三张纸条 · Scene T19-20`

### Requirement: Item nodes render as filled diamonds; clusters spread when crowded

The shipped demo SHALL draw item entities as a 4-point diamond polygon with
non-empty `points` and fill equal to the current state's `viz_state.color`,
independent of zoom (the label may hide below 0.75; the shape must not).
The legend SHALL include Item once item entities are present.

#### Scenario: Item diamond visible and filled
- **WHEN** the atlas panel renders the demo project at any tick >= 5
- **THEN** every visible item node has a polygon with four points and fill equal to its state viz color

#### Scenario: Anchors separated and crowded cluster ringed
- **WHEN** the panel renders tick 10 and tick 20
- **THEN** no two visible location anchor cards overlap and the 13-member hotel cluster splits across two rings

### Requirement: Anchors separated and crowded clusters ringed

Location anchors SHALL be placed so no two location cards overlap at fit
zoom (`dx >= 0.21` or `dy >= 0.11` in normalized canvas coordinates;
validate WARN `NDSTG_CANVAS_OVERLAP`). Focus clusters with more than six
members SHALL use a second outer ring instead of overpacking one circle.

#### Scenario: Crowded cluster splits
- **WHEN** the panel renders tick 20's hotel cluster (13 members)
- **THEN** focus members split across two rings and visible location anchor cards do not overlap

### Requirement: Focus membership is one tightened predicate

Focus membership SHALL be the same predicate in both the cluster
layout and the frame box (implemented in both, not shared): focus =
the primary anchor (once it has appeared in the layout), or a scene
participant whose anchor is the primary location. All other entities
SHALL render as context outside the frame, preferably on an outer
ring around their own anchor; their belonging edge SHALL connect them
to their own anchor.

#### Scenario: Cross-place participant stays outside the frame

- **WHEN** the cursor is at a scene tick where a participant's current
  state anchors at a non-primary location
- **THEN** that participant renders as context at that other anchor,
  outside the focus frame, with its belonging edge to that anchor

### Requirement: Focus frame is the tightened members' bounding box

The panel SHALL draw a dashed frame around the focus group (primary
anchor plus Focus-membership members): their bounding box with
per-kind half-extents plus 16px padding (edge geometry excluded).
The frame group paints above every node and is non-interactive. It
carries a title (all source chapters, scene id, scene title), a
"Tick n/total" chip, and a 2px tick-in-scene progress bar. Fitting
centres the frame without overflowing the canvas.

#### Scenario: Frame follows the scene

- **WHEN** the cursor enters a scene at its first tick
- **THEN** a frame titled with that scene's id and name encloses its
  primary anchor and the entities anchored there, with progress at
  the scene start

#### Scenario: Frame title names every source chapter

- **WHEN** the cursor is inside a cross-chapter scene
- **THEN** the frame title contains the chapter range (English
  `Ch.a–b` or Chinese `第a–b章`)

#### Scenario: Title never covered

- **WHEN** the panel renders any tick
- **THEN** the frame group is painted above every node (later in
  paint order), the whole frame group is non-interactive, a solid
  strip backs the title/tick text, and the title bounding box
  intersects no visible node rect

### Requirement: Frame title truncation keeps identity

Long frame titles SHALL truncate with an ellipsis inside the smaller
of the frame strip and the world, never shifted off the world edge,
always keeping the scene id visible (tail text sheds first). The full
title SHALL ride on the title element's `<title>`/aria-label, the
strip SHALL size to the shown text plus the tick chip, and
`ndstgFocusBox` SHALL return null when box width/height are
non-finite or ≤0.

#### Scenario: Long title truncates with scene id kept

- **WHEN** a scene's full frame title is wider than the frame strip or
  the remaining world width
- **THEN** the shown title ends with an ellipsis, still contains the
  scene id, fits inside the strip and the world, and the tick chip
  does not overlap the title text; the full title text is available on
  the title element

### Requirement: Ring radii are preferred, with flagged fallbacks

Ring radii SHALL be preferred radii from the anchor's free space `f`:
`r1 = min(158, max(132, f - 96))`, `r2 = r1 + 96`; bands take ordered
members 1–6 then the rest; preferred context radius `r1(anchor) + 96`.
Placement SHALL search from the ladder angle, avoid cards/placed
pills and the frame zone, and clamp pill centres inside the world by
per-kind half-extents plus 6 inset. Disjointness is a shipped-data
outcome, not a construction guarantee.

#### Scenario: Focus pills disjoint at crowded ticks

- **WHEN** the panel renders the shipped demo's crowded ticks at fit
  zoom
- **THEN** no two visible focus-member pill rects intersect, and no
  pill is clipped by a world edge

#### Scenario: Two-ring split stays disjoint

- **WHEN** a scene's focus group exceeds six members
- **THEN** members split across the two preferred rings and pairwise
  pill rects remain disjoint at fit zoom on shipped data

#### Scenario: Degraded placement is surfaced

- **WHEN** a forced-crowded layout cannot place every pill cleanly
- **THEN** affected entities carry a degraded kind (`overlap` /
  `in-frame` / `far-from-anchor`), context fallbacks stay outside the
  frame zone when one exists, and the panel notice reports the
  degraded count

### Requirement: Carried non-participants render quiet

Quiet SHALL be exactly: non-location, non-faded, state tick ≠ cursor,
not a scene participant, AND (k < 0.75 OR within 0.02 of the fit scale
when that scale is below the 2.0 clamp). Under `.quiet`, CSS hides
name/status until hover, selection or keyboard focus; while any quiet
node exists the zoom row hints the hidden-label count. Separately,
`.zoom-low` hides status text for every node below 0.75; the
participant exemption covers the pill name only.

#### Scenario: Quiet carried labels

- **WHEN** the panel fits a tick where a non-participant's state
  predates the cursor
- **THEN** that node's name text is hidden at fit zoom (even when the
  fit scale is above 0.75), shows on hover/focus/selection, a carried
  participant's pill name stays visible throughout (its status
  text still hides below 0.75), and the zoom row hints at the
  hidden labels

### Requirement: Background anchors dim

Anchors that are neither the primary nor host a current participant
SHALL dim (opacity and name weakened) and SHALL restore on hover,
focus, focus-within or selection. Primary and participant-hosting
anchors keep full strength.

#### Scenario: Background anchor dims, primary stands out

- **WHEN** the panel renders a tick with several visible anchors
- **THEN** only the primary and participant-hosting anchors render at
  full strength; others dim until interacted with

### Requirement: Non-finite geometry never poisons the atlas

Every view-scale computation (fit, zoom buttons, wheel) SHALL clamp
to [0.4, 2] with a finite fallback. Non-finite entity spots SHALL be
dropped at draw entry and counted into the degraded notice; a draw
exception SHALL be logged with tick context, toast once, and leave
the previous frame intact.

#### Scenario: Corrupt spot does not kill the panel

- **WHEN** an entity's computed spot is non-finite
- **THEN** that node is hidden, the degraded notice counts it, and the
  rest of the atlas still draws
