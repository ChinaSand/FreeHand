# ndstg-atlas-panel (delta: chapter sources & shipped scene fields)

## MODIFIED Requirements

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
