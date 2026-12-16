# ndstg-atlas-panel (delta)

## MODIFIED Requirements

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


## ADDED Requirements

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
