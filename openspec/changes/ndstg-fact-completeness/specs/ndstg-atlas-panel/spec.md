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
