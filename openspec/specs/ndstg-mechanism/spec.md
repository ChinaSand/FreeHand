# ndstg-mechanism Specification

## Purpose

TBD - created by archiving change ndstg-mechanism. Update Purpose after archive.

## Requirements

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

### Requirement: validate checks every structural invariant

`freehand ndstg validate <path>` SHALL check each invariant as its own group
with locators, emitting PASS only for checks that ran over verifiable
records (SKIP / `not_run_checks` otherwise): tick continuity (gaps
summarized, duplicates counted); duplicate/missing string ids; entity-type
and edge-category enums; lifespan extremes; state-tick records; tick↔entity
and tick↔edge bidirection (both directions); scene seamless partition and
tick-scene resolution; chapter union, chapter numbering (present, unique)
and `source_chapters` resolution; primary/state locations (present, location
type); state scene containment; participant presence/type/resolution;
spatial endpoints; direction enum when declared; collection normalization
(non-list fields and non-dict rows FAIL per field); and WARN-only viz
presence/types, participant state candidates, and location drift (exempt
when `spatially_unified: false`). Counts SHALL expose both units (`checks`
groups and `issues` lines). Any FAIL exits 1; WARN-only exits 0; `--json`
prints one line. The shipped demo SHALL report PASS 16 / WARN 25 / FAIL 15
(headline units) with only spatial-endpoint and direction FAILs.

#### Scenario: Shipped defects detected
- **WHEN** validate runs on `ndstg-data.js`
- **THEN** `EDGE_SPATIAL_003` fails `NDSTG_SPATIAL_ENDPOINTS` and all 14 `EDGE_INT_*` state points fail `NDSTG_DIRECTION`, with tick/scene/chapter invariants passing

#### Scenario: Clean project
- **WHEN** validate runs on a minimal consistent fixture
- **THEN** every applicable check passes and the exit code is 0

#### Scenario: Hooks consume JSON
- **WHEN** validate runs with `--json`
- **THEN** stdout is a single parseable JSON line and the exit code still reflects FAIL presence

### Requirement: eval replays the state slice at a tick

`freehand ndstg eval <path> [--tick N]` SHALL list, per entity, the current
state point at or before the tick (default: the maximum tick), its location,
its `status_tag`, and whether it is faded (past a parseable lifespan; a
malformed lifespan is noted, not guessed), and, per scene, each
participant's locations from state points inside the scene range at or
before the tick, with `consistent` true/false only when such locations exist
(null otherwise, `has_state` separate). A tick outside `[min, max]` or an
empty project SHALL be a clean error (exit 1; JSON `ok:false`+`error`).
Output SHALL be a compact text table, or one JSON line with `--json`.

#### Scenario: Slice after a death
- **WHEN** eval runs at tick 5 on the shipped data
- **THEN** 李薇薇 shows her tick-5 state as active and 精神病人 shows faded

#### Scenario: Slice at the end carries forward
- **WHEN** eval runs without `--tick`
- **THEN** the slice is the maximum tick, 李薇薇 still shows state_tick 5 faded, and an out-of-range `--tick` errors cleanly

### Requirement: audit lists chapter-text candidates without writing

`freehand ndstg audit <path> --chapters DIR[:RANGE]` SHALL read
`chapterN_content.txt` files (strict UTF-8, per-file errors reported) over
the range and report, without modifying data: frequent person-name
candidates (≥3 hits, excluding canonical names/aliases/fragments, capped
with a total), prop-word hits with chapter:line (built-in list, `--props`
overridable), rule-statement lines, and event-word lines, plus missing
counts (enumerated capped). Successful audits exit 0 (candidates are never
errors); failure to audit at all — project load failure, nonexistent chapter
directory, zero files read over an explicit range — exits 1 with
`ok:false`; bad range syntax exits 2.

#### Scenario: Family candidates surface (manual verification)
- **WHEN** audit runs on chapters 1–10 of the real novel directory against the shipped data
- **THEN** 妹妹， 爷爷， and 奶奶 appear in `person_candidates` (offline tests pin the same behavior on fixtures)

#### Scenario: Partial missing stays a warning
- **WHEN** part of the requested range has no file but some chapters read
- **THEN** `missing_count` is reported and the exit code is still 0

### Requirement: Workflow rides skill, slash commands, and user hooks only

NDSTG capability SHALL reach the model only through bash
(`freehand ndstg`), the `ndstg` skill, the slash commands, and
optional user hooks (`pre_bash` blocking aside, hooks write logs
only); no model tool, sub-agent, prompt change, or `runtime/` change
SHALL be introduced. The skill SHALL document the flow, the schema
constraints, and the validate→eval→audit loop; every fact stays
traceable to a chapter line.

#### Scenario: Skill is discoverable

- **WHEN** a session starts in this repository
- **THEN** the `ndstg` skill (name and description with 解构/图谱/NDSTG/时空
  triggers) is listed from `.freehand/skills/ndstg/SKILL.md`

#### Scenario: No model-visible surface changed

- **WHEN** the change is applied
- **THEN** `prompt.md`, `tool_specs` and `src/freehand/runtime/` are
  untouched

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

### Requirement: Workflow docs carry no case material

The skill, the three commands and the AGENTS.md NDSTG section SHALL
state only generic rules and decision procedures: no book title,
personal names, chapter/scene/tick numbers, concrete events, or case
numbers. Degenerate claims SHALL be rewritten as rule + judging
procedure, never as anecdote. The spec deltas of this change SHALL
likewise carry no case material, so syncing specs persists none.

#### Scenario: Workflow docs carry no case material

- **WHEN** the skill, the three commands, the AGENTS.md NDSTG section
  and this change's spec deltas are scanned against the test wordlist
  (book title, cast names/aliases, numbered chapter/scene/tick
  patterns, concrete case words)
- **THEN** no wordlist entry matches

### Requirement: Arguments resolve through fallback chains

The docs SHALL resolve missing arguments through written fallback
chains (data path; chapter directory with the novel-originals root
named generically and probed in a written order), asking one
consolidated options-bearing question only when candidates are
indistinguishable or deletion is irreversible. Participant-state and
drift WARNs follow the written procedures (`spatially_unified: false`
exemption included).

#### Scenario: Missing arguments resolve without asking

- **WHEN** a slash command runs with no data-path argument
- **THEN** the agent resolves the path through the fallback chain and
  proceeds; it asks one consolidated question only if candidates are
  indistinguishable or deletion is irreversible

### Requirement: Candidates disposed, completion judged autonomously

The docs SHALL dispose audit candidates per item (grounded → modelled,
noise → named in the report), run eval per tick (consistency = each
participant's slice location equals its state `location_id`), and
complete only when validate is clean, eval is consistent and every
candidate is disposed. Three fruitless rounds on one class SHALL
escalate in the report, not stop the run; the final message states the
verdict and never ends in a question.

#### Scenario: Candidate disposition is complete

- **WHEN** a fix run ends
- **THEN** every audit candidate is modelled with a line anchor or
  named as noise, and the report states the verdict without ending in
  a question
