# ndstg-mechanism (delta)

## MODIFIED Requirements

### Requirement: NDSTG data loads from single file or project directory

The CLI SHALL load an NDSTG project from a `.js` file holding a
`window.<name> = {...}` JSON assignment (selected among candidates by
recognized NDSTG keys, decoys in strings/comments ignored, JS string
concatenation collapsed, suffix case-insensitive), from a single `.json`
file, or from a directory whose `manifest.json` and merged `*.json` shards
( `snapshots/` and hidden dirs excluded, outside-root symlinks skipped, each
exclusion/conflict noted) contribute the `ticks`, `scenes`, `chapters`,
`entities`, and `edges` lists plus project metadata. All forms SHALL produce
the same Project dict shape. An unreadable/unrecognized path SHALL fail
cleanly (`NDSTG_LOAD`, exit 1), never a traceback; malformed rows inside
parsed data SHALL become validate issues, never exceptions.

#### Scenario: Shipped demo file
- **WHEN** `freehand ndstg validate src/freehand/web/ndstg-data.js` runs
- **THEN** the window assignment parses (20 ticks, 12 scenes, 10 chapters, 49 entities, 33 edges)

#### Scenario: Directory project
- **WHEN** a directory with `manifest.json` and shard files is validated
- **THEN** lists merge across shards, snapshots are excluded with a note, and manifest metadata is kept

#### Scenario: Garbage input
- **WHEN** the path is missing or unparseable
- **THEN** output is a single FAIL line (JSON: `passed_checks` empty, `counts.PASS` 0), exit 1, no traceback

## ADDED Requirements

### Requirement: Location anchor and canvas separation checks

`freehand ndstg validate` SHALL check that each state's `location_id`
location has a first state tick <= the referencing state tick (FAIL
`NDSTG_LOCATION_ANCHOR`) and that location `canvas_pos` pairs keep
`|dx| >= 0.21` or `|dy| >= 0.11` (WARN `NDSTG_CANVAS_OVERLAP`).

#### Scenario: Reference before anchor debut fails
- **WHEN** a state at tick 2 references a location whose first state is tick 16
- **THEN** validate reports NDSTG_LOCATION_ANCHOR FAIL

#### Scenario: Overlapping anchors warn
- **WHEN** two location entities share canvas_pos within 0.21/0.11
- **THEN** validate reports NDSTG_CANVAS_OVERLAP WARN

### Requirement: Edge endpoint presence and carried eval status

`freehand ndstg validate` SHALL check every edge state's endpoints fall
inside their entity lifespans at the edge state's tick unless the state
declares `retrospective: true` (FAIL `NDSTG_EDGE_ENDPOINT`). `eval` SHALL
report carried-forward states as status `carried` (distinct from `active`)
with a `carried` boolean.

#### Scenario: Retrospective edge exempt, live edge outside lifespan fails
- **WHEN** an edge state at tick 14 joins an endpoint dead since tick 1
- **THEN** it FAILs NDSTG_EDGE_ENDPOINT unless `retrospective: true`

#### Scenario: Carried state flagged
- **WHEN** eval slices tick 10 and an entity's latest state is tick 2
- **THEN** its status is `carried` with `carried: true`
