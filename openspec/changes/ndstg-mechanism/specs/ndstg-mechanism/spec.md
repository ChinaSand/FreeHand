# ndstg-mechanism (new capability)

## ADDED Requirements

### Requirement: NDSTG data loads from single file or project directory

The CLI SHALL load an NDSTG project from a `.js` file holding a
`window.<name> = {...}` JSON assignment (JS string concatenation collapsed),
from a single `.json` file, or from a directory whose `manifest.json` and
recursively merged `*.json` shards contribute the `ticks`, `scenes`,
`chapters`, `entities`, and `edges` lists plus project metadata. All three
forms SHALL produce the same Project dict shape for validate, eval, and
audit. A path that cannot be read or parsed SHALL fail cleanly (one
`NDSTG_LOAD` FAIL, exit 1), never a traceback, and malformed rows inside
parsed data SHALL become validate issues rather than exceptions.

#### Scenario: Shipped demo file
- **WHEN** `freehand ndstg validate src/freehand/web/ndstg-data.js` runs
- **THEN** the window assignment parses (20 ticks, 12 scenes, 20 entities, 17 edges)

#### Scenario: Directory project
- **WHEN** a directory with `manifest.json` and shard files is validated
- **THEN** lists merge across shards and the manifest metadata is kept

#### Scenario: Garbage input
- **WHEN** the path is missing or unparseable
- **THEN** output is a single FAIL line (JSON: `passed_checks` empty), exit 1, no traceback

### Requirement: validate checks every structural invariant

`freehand ndstg validate <path>` SHALL check, each as its own PASS/WARN/FAIL
group with entity/tick/scene locators: tick sequence continuity; duplicate
ids; entity-type enum; lifespan vs state extremes with strictly increasing
state ticks; state ticks present in `ticks[]`; tick↔entity and tick↔edge
state bidirection; scenes seamlessly partitioning the tick span; chapter
ranges equal to member-scene unions; scene `source_chapters` resolving to
chapter objects; primary and state locations being location entities; state
scenes existing and containing their tick; participants resolving; spatial
topology endpoints being locations; `direction` enum membership; and, at
WARN level only, viz completeness, participants lacking an in-range state
point, and state-location drift from the scene primary (exempt when the
scene declares `spatially_unified: false`). Any FAIL SHALL exit 1; WARN-only
SHALL exit 0. `--json` SHALL print one JSON line with counts, passed checks,
and issues. The shipped demo data SHALL report exactly the spatial-endpoint
and direction FAILs (15) with the core invariants passing.

#### Scenario: Shipped defects detected
- **WHEN** validate runs on `ndstg-data.js`
- **THEN** `EDGE_SPATIAL_003` fails `NDSTG_SPATIAL_ENDPOINTS` and all 14 `EDGE_INT_*` state points fail `NDSTG_DIRECTION`, with tick/scene/chapter invariants passing

#### Scenario: Clean project
- **WHEN** validate runs on a minimal consistent fixture
- **THEN** every check passes and the exit code is 0

#### Scenario: Hooks consume JSON
- **WHEN** validate runs with `--json`
- **THEN** stdout is a single parseable JSON line and the exit code still reflects FAIL presence

### Requirement: eval replays the state slice at a tick

`freehand ndstg eval <path> [--tick N]` SHALL list, per entity, the current
state point at or before the tick (default: the maximum tick), its location,
its `status_tag`, and whether it is faded (past `lifespan_ticks`), and, per
scene, each participant's in-range state locations against the scene primary
location. Output SHALL be a compact text table, or one JSON line with
`--json`.

#### Scenario: Slice after a death
- **WHEN** eval runs at tick 5 on the shipped data
- **THEN** 李薇薇 shows her tick-5 state as active and 精神病人 shows faded

#### Scenario: Slice at the end
- **WHEN** eval runs without `--tick`
- **THEN** the slice is the maximum tick and 李薇薇 shows faded

### Requirement: audit lists chapter-text candidates without writing

`freehand ndstg audit <path> --chapters DIR[:RANGE]` SHALL read
`chapterN_content.txt` files over the range (listing missing chapters) and
report, without modifying data: frequent person-name candidates (≥3 hits,
excluding canonical names and aliases), prop-word hits with chapter:line
locations (built-in list, `--props` overridable), rule-statement lines, and
event-word lines. Audit SHALL always exit 0; candidates are prompts for
human judgment, never errors. On chapters 1–10 of the shipped novel it SHALL
surface the unnamed family terms （妹妹/爷爷/奶奶） as person candidates.

#### Scenario: Family candidates surface
- **WHEN** audit runs on chapters 1–10 against the shipped data
- **THEN** 妹妹， 爷爷， and 奶奶 appear in `person_candidates` and rule lines include the 万分之一 / 只杀觉醒者 lines

#### Scenario: Missing chapters do not fail the run
- **WHEN** part of the requested range has no file
- **THEN** the missing numbers are listed and the exit code is still 0

### Requirement: Workflow rides skill, slash commands, and user hooks only

NDSTG capability SHALL reach the model only through bash (`freehand ndstg`),
the `ndstg` skill, the `/ndstg-deconstruct|fix|verify` slash commands, and
optional user-configured hooks; no model tool, sub-agent, prompt change, or
`runtime/` change SHALL be introduced. The skill SHALL document the
deconstruction flow, schema constraints, known pitfalls, and the
validate→eval→audit loop (stop and report after three failed rounds; never
relax the standard; every fact traceable to a chapter line).

#### Scenario: Skill is discoverable
- **WHEN** a session starts in this repository
- **THEN** the `ndstg` skill (name and description with 解构/图谱/NDSTG/时空 triggers) is listed from `.freehand/skills/ndstg/SKILL.md`

#### Scenario: No model-visible surface changed
- **WHEN** the change is applied
- **THEN** `prompt.md`, `tool_specs`, and `src/freehand/runtime/` are untouched and `ndstg-data.js` has a zero diff
