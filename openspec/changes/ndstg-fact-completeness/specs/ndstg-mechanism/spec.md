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
- **THEN** the window assignment parses (20 ticks, 12 scenes, 10 chapters, 47 entities, 32 edges)

#### Scenario: Directory project
- **WHEN** a directory with `manifest.json` and shard files is validated
- **THEN** lists merge across shards, snapshots are excluded with a note, and manifest metadata is kept

#### Scenario: Garbage input
- **WHEN** the path is missing or unparseable
- **THEN** output is a single FAIL line (JSON: `passed_checks` empty, `counts.PASS` 0), exit 1, no traceback
