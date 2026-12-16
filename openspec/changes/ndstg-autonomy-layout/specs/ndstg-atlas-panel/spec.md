# ndstg-atlas-panel (delta)

## MODIFIED Requirements

### Requirement: Location sandbox with clustering and migration

Location entities SHALL be permanent anchors: once a location has any state point
at or before the cursor it SHALL render at its recorded `canvas_pos` (remapped into
the world viewBox) and SHALL NOT be hidden or faded by later ticks. Non-location
entities SHALL be placed by clustering around the anchor named by their current
state point's `location_id`; entities whose current state has no usable
`location_id` SHALL anchor at the current scene's primary location. When a
tick change moves an entity's `location_id`, the node SHALL migrate to the new
anchor's cluster (animated transition ≤300ms). Placement SHALL be
deterministic: identical inputs produce identical coordinates, with no
randomness.

#### Scenario: Anchor persists after its scene passes
- **WHEN** the cursor moves past 夜路's tick-1 scene to tick 10
- **THEN** 夜路 still renders as an anchor card at its recorded position, unfaded

#### Scenario: Node migrates with its location
- **WHEN** the cursor moves from tick 1 to tick 3
- **THEN** 高阳's node sits beside 夜路 at tick 1 and beside 达万广场 at tick 3 (his tick-3 `location_id`), not at one fixed personal position

#### Scenario: Deterministic layout
- **WHEN** the cluster layout is computed twice for the same tick
- **THEN** every entity's coordinates are identical

### Requirement: Focus subgraph frame

The panel SHALL draw a dashed frame around the focus group (primary anchor
plus the focus members defined in Focus membership, rings and quiet
context), computed as the bounding box of the focus-group nodes (per-kind
half-extents: location 92×34, character 76×24, rule 24×28) plus 16px
padding; edge geometry is not included in the box. The frame SHALL carry a
title naming all of the scene's source chapters (range form for contiguous
numbers, titles joined by `/`), scene short id and scene title
("焦点子图 · 第X–Y章 SNN · 场景名" or its English equivalent), a mono
"Tick n/total" chip, and a 2px progress bar showing tick-in-scene progress.
`ndstgFocusBox` SHALL return the full list as `chapters` while keeping
`chapter` as the first source chapter. Progress SHALL be
`(tick − start) / (end − start)` clamped [0,1] (single-tick scene: 1).
Fitting the view SHALL centre this frame in the canvas without overflowing it.

#### Scenario: Frame follows the scene
- **WHEN** the cursor enters scene SC_0006 at tick 10
- **THEN** a frame titled with SC_0006 and its scene name encloses 殡仪馆茶水间 and the entities at that anchor, with progress at the scene start

#### Scenario: Frame title names both chapters of SC_0012
- **WHEN** the cursor is inside SC_0012
- **THEN** the frame title contains `Ch.9–10` (English) or `第9–10章` (Chinese)

#### Scenario: Title never covered
- **WHEN** the panel renders any tick
- **THEN** the frame group is painted above every node (later in paint order), its rect and progress bar are non-interactive, a solid strip backs the title/tick text, and the title bounding box intersects no visible node rect

## ADDED Requirements

### Requirement: Focus membership is one tightened predicate

Focus membership SHALL be one predicate shared by the cluster layout and
the frame box: focus = the primary anchor, or a scene participant whose
anchor is the primary location. All other entities SHALL render as context
on an outer ring around their own anchor, outside the frame; their
belonging edge SHALL connect them to their own anchor.

#### Scenario: Cross-place participant stays outside the frame
- **WHEN** the cursor is at the funeral tick and a participant's current state anchors at the hall
- **THEN** that participant renders as context at the hall anchor, outside the focus frame, with its belonging edge to the hall

### Requirement: Ring radii adapt to free space

Ring radii SHALL follow the anchor's free space `f` (centre distance to
the nearest world edge): `r1 = min(158, max(132, f - 96))`,
`r2 = r1 + 96`; bands take ordered members 1–6 then the rest; the context
radius is `r1(anchor) + 96`. Pill centres SHALL clamp inside the world by
per-kind half-extents plus a 6-unit inset.

#### Scenario: Focus pills disjoint at crowded ticks
- **WHEN** the panel renders ticks 12, 19 and 20 at fit zoom
- **THEN** no two visible focus-member pill rects intersect, and no pill is clipped by a world edge

#### Scenario: Two-ring split stays disjoint
- **WHEN** a scene's focus group exceeds six members
- **THEN** members split across the two rings and pairwise pill rects remain disjoint at fit zoom

### Requirement: Carried non-participants render quiet

Carried non-participants (state tick ≠ cursor, not a scene participant)
SHALL render quiet: dashed, dimmed, and name/status hidden below 0.75 zoom
(including fit view) until hover, selection or keyboard focus. Carried
participants SHALL keep their labels at every zoom.

#### Scenario: Quiet carried labels
- **WHEN** the panel fits a tick where a non-participant's state predates the cursor
- **THEN** that node's name text is hidden at fit zoom, shows on hover/focus/selection, and a carried participant's name stays visible throughout

### Requirement: Background anchors dim

Anchors that are neither the primary nor host a current participant SHALL
dim (opacity and name weakened) and SHALL restore on hover, focus or
selection. Primary and participant-hosting anchors keep full strength.

#### Scenario: Background anchor dims, primary stands out
- **WHEN** the panel renders a tick with several visible anchors
- **THEN** only the primary and participant-hosting anchors render at full strength; others dim until interacted with
