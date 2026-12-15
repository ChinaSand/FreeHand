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

The panel SHALL list chapters and their scenes. Selecting a scene SHALL bound the tick
cursor to that scene's `tick_range` (drag and playback clamp inside) at the scene start,
and show its `narrative_time` three elements, primary location, `factual_summary` and
participants. Visibility follows lifespan/state carry-forward, not scene membership.

#### Scenario: Scene selected
- **WHEN** the person selects scene SC_0006 (殡仪馆茶水间摊牌， ticks 10–11)
- **THEN** the cursor sits at tick 10 and cannot leave ticks 10–11 by dragging or playing, the readout names the scene and its narrative-time expression, and the non-faded edges are exactly those with a state at or before tick 10 whose endpoints are both alive (EDGE_INT_003/004/005/007); 李薇薇 (dead at tick 5) renders faded

#### Scenario: Chapter listing
- **WHEN** the panel is opened
- **THEN** all 10 chapters (CH_0001–CH_0010) and their scenes are listed with titles

### Requirement: Tick cursor replays entity and edge state

A range cursor plus Play/Pause SHALL move through ticks `1..20`. At cursor tick *t*: an
entity SHALL render normally only when a state point at or before *t* exists within its
`lifespan_ticks`; after its lifespan ends it SHALL render faded (greyed), not removed.
Edges follow the same rule from their state timelines. The readout SHALL show the scene
name, `narrative_time.expression`, the tick number, and the current tick's `summary`.

#### Scenario: Before first appearance
- **WHEN** the cursor is at tick 1
- **THEN** only entities with a tick-1 state point (高阳， 精神病人， 夜路） are non-faded

#### Scenario: After a death
- **WHEN** the cursor is past tick 5
- **THEN** 李薇薇 renders faded with her tick-5 death state (lifespan ends at tick 5, which is also her last state point)

#### Scenario: Play advances then stops at the end
- **WHEN** Play is pressed
- **THEN** the cursor advances through ticks and stops, with the button back to Play, at the last tick

### Requirement: Spatial graph renders recorded layout deterministically

Nodes SHALL be placed from `viz_base.canvas_pos` normalized into the SVG viewBox; nodes
without `canvas_pos` SHALL use a deterministic fallback placement (stable across reloads,
never random). Node shape SHALL follow `viz_base.shape` or `entity_type`; node colour
SHALL follow the current tick's `viz_state.color` with a per-type fallback; labels SHALL
be `canonical_name`. `spatial_topology` and `entity_interaction` edges SHALL be visually
distinguishable (dash/colour) and covered by the legend.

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

The legend SHALL list only entity types and edge categories actually present in the data
(this arc: character, location, faction_or_rule; spatial_topology, entity_interaction —
no invented `item`). With no data at all, the panel SHALL show an explicit empty state
instead of a blank graph.

#### Scenario: Legend matches data
- **WHEN** the panel renders the demo project
- **THEN** the legend names character/location/faction_or_rule and both edge categories, and does not name item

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
