# ndstg-atlas-panel (delta)

## MODIFIED Requirements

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

The panel SHALL draw a dashed frame around the focus group (primary
anchor plus Focus-membership members): the members' bounding box
(per-kind half-extents, 16px padding; edge geometry excluded).
The whole frame group paints above every node and is
non-interactive. It carries a title (all source chapters, scene short
id, scene title), a "Tick n/total" chip, and a 2px tick-in-scene
progress bar (`(tick − start) / (end − start)` clamped [0,1]; a
single-tick scene reads 1). `ndstgFocusBox` keeps `chapter` as the
first source chapter while `chapters` lists them all. Fitting SHALL
centre the frame without overflowing the canvas.

#### Scenario: Frame follows the scene

- **WHEN** the cursor enters a scene at its first tick
- **THEN** a frame titled with that scene's id and name encloses its
  primary anchor and the entities anchored there, with progress at the
  scene start

#### Scenario: Frame title names both chapters of SC_0012

- **WHEN** the cursor is inside a scene whose sources span two
  contiguous chapters
- **THEN** the frame title contains the chapter range (English
  `Ch.a–b` or Chinese `第a–b章`)

#### Scenario: Title never covered

- **WHEN** the panel renders any tick
- **THEN** the frame group is painted above every node (later in paint
  order), the whole frame group is non-interactive, a solid strip
  backs the title/tick text, and the title bounding box intersects no
  visible node rect

## ADDED Requirements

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
