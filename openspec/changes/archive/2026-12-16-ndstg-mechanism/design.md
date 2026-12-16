# Design: ndstg-mechanism

Context: Freehand's agent has exactly one tool (`bash`, `runtime/agent.py`
`tool_specs`) and the repo rules forbid adding a sub-agent/tool for the model or
changing `prompt.md`/tool descriptions as part of another task. New capability
therefore travels the established, config-only routes: a bash-callable CLI
subcommand (the `mcp` precedent — servers are reached from bash, never turned
into model tools), a skill (`.freehand/skills/`, listed by name/description/path
in the first message), slash-command files (`.freehand/commands/`), user hooks
in `~/.freehand/config.json`, and project instructions (`AGENTS.md` via
`session.context_block`). This change uses the first four of those and adds
nothing to `runtime/` (which must stay stdlib-only and importable on Python
3.9); `ndstg.py` lives at `src/freehand/` top level like `mcp.py`.

## Loader: path -> Project dict

`load_project(path)` is the single seam; validate/eval/audit and the future UI
consume its dict, never raw files.

- **File `.js`** (suffix case-insensitive; content sniff `window.` for other
  suffixes): scan for `window.<name> = {` at statement positions with string/
  comment awareness (decoys inside literals or comments never win), take each
  candidate's brace-balanced object literal (string-aware, so braces/quotes
  inside strings are safe), collapse JS `"..." + "..."` concatenation, and
  select the assignment whose object carries recognized NDSTG lists. Exactly
  one candidate total is accepted unrecognized (shape defects then become
  validate issues); several recognized candidates are ambiguous and raise.
- **File `.json`** (strict UTF-8): `json.loads`, then merge (below). A file
  with no recognized lists/metadata raises `NdstgError` rather than returning
  an empty accumulator.
- **Directory**: `manifest.json` (if present) contributes `project_meta`/
  `project`, `schema`, and any embedded lists (merged once — the second pass
  skips the manifest file). Then every `*.json` outside `snapshots/` and
  hidden directories is merged, in sorted order. Shards resolving outside the
  project root via symlink are skipped. Excluded/skipped shards and
  conflicting `project_meta`/`schema` values are recorded as loader
  diagnostics (`_loader_notes`) that validate surfaces as one WARN line each
  — never silently first-win, never silently dropped. A non-empty shard set
  contributing zero NDSTG rows raises.

Merge rules (`_merge`): dicts contribute top-level lists
`ticks/scenes/chapters/entities/edges` (extended in encounter order; a
present-but-not-a-list value is noted, not ignored); bare lists classify
**per row** (by `entity_id` / `edge_id` / `scene_id`+`tick_range` /
`chapter_id` / `tick`+`scene_id`), with unclassified rows noted individually.
`NdstgError` is raised only for loader failures (missing path, invalid
UTF-8/JSON — including `RecursionError` from pathological nesting, no
recognized window assignment, no recognized lists); shape defects inside
parsed data never raise — they become validate issues. In validate JSON,
`NDSTG_LOAD` means loader failure only (exit 1, `passed_checks: []`,
`counts.PASS == 0`); collection/shape defects carry their own check ids.

## Validate checks

Each check emits one PASS line only when it actually ran over verifiable
records; otherwise it is SKIP (text) / `not_run_checks` (JSON) — never a
vacuous PASS. Exit 1 iff any FAIL; WARN-only exits 0. `--json` prints one
line: `{path, ok, counts, passed_checks, warned_checks, failed_checks,
not_run_checks, issues[]}`.

**Counts units**: `counts.checks` counts CHECKS groups (PASS = ran clean,
WARN = ran with only WARNs, FAIL = ran with ≥1 FAIL, not_run = nothing to
verify); `counts.issues` counts individual issue lines by level. The legacy
headline fields `counts.PASS/WARN/FAIL` keep their original meaning
(PASS = clean checks, WARN/FAIL = issue lines) so the shipped-data fixture
stays readable; both units are exposed side by side to end the ambiguity.

| ID | Level | Invariant |
|---|---|---|
| NDSTG_TICK_SEQUENCE | FAIL | tick records exist, are ints (bool is not an int), cover [min..max] — gaps summarized in O(n log n) via Counter + interval arithmetic (one FAIL with range+count), duplicates via Counter. `{1, 10^6}` finishes fast; total issues capped |
| NDSTG_DUP_ID | FAIL | entity/edge/scene/chapter ids present, string-typed, and unique |
| NDSTG_ENTITY_TYPE | FAIL | `entity_type ∈ {character, location, item, faction_or_rule}` |
| NDSTG_LIFESPAN | FAIL | state ticks strictly increasing; `lifespan_ticks == [min, max]` of state ticks; non-empty timeline |
| NDSTG_STATE_TICK | FAIL | every state tick has a `ticks[]` record |
| NDSTG_TICK_ENTITY | FAIL | tick `changed_entities` == state points claim both ways |
| NDSTG_TICK_EDGE | FAIL | tick `changed_edges` == edge state points both ways |
| NDSTG_SCENE_PARTITION | FAIL | scenes' `tick_range` tile the tick span seamlessly (no gap/overlap/inversion/malformed); each tick's `scene_id` exists and its range contains the tick. With no integer ticks the check FAILs ("cannot be verified"), never vacuously passes |
| NDSTG_CHAPTER_UNION | FAIL | chapter `tick_range` == union of member scenes; members exist; non-empty |
| NDSTG_SOURCE_CHAPTERS | FAIL | every `scene.source_chapters` entry is a positive int resolving to a chapter object; raw entries reported |
| NDSTG_CHAPTER_NUMBER | FAIL | every chapter resolves a number (`source_chapter` > 0 preferred, else id digits); duplicate numbers FAIL |
| NDSTG_PRIMARY_LOCATION | FAIL | scene `primary_location_id` is a `location` entity |
| NDSTG_STATE_LOCATION | FAIL | state `location_id` present (missing = FAIL) and a `location` entity |
| NDSTG_STATE_SCENE | FAIL | state `scene_id` exists and state tick lies inside its range |
| NDSTG_PARTICIPANT_REF | FAIL | `participant_ids` present, a list, and every entry resolves to an entity |
| NDSTG_PARTICIPANT_STATE | WARN | participant has ≥1 state point inside the scene range (candidate: unchanged presence vs never present — human judgment, not a hard rule) |
| NDSTG_EDGE_CATEGORY | FAIL | `edge_category ∈ {spatial_topology, entity_interaction, rule_application}` (unknown/missing FAILs before endpoint rules run) |
| NDSTG_SPATIAL_ENDPOINTS | FAIL | `spatial_topology` both ends are `location` entities |
| NDSTG_DIRECTION | FAIL | `direction` is OPTIONAL; when present — edge-level or state-level — it must be ∈ `{directed, undirected}`. When no direction value exists anywhere the check is not-run, not PASS |
| NDSTG_VIZ | WARN | `viz_base` present; state `viz_state` present with string `color` and/or string `status_tag` (wrong types WARN); edge `viz_edge` present |
| NDSTG_LOCATION_DRIFT | WARN | state `location_id` == scene primary, unless scene declares `spatially_unified: false` |
| NDSTG_COLLECTION | FAIL | collections are lists of objects: top-level lists, `state_timeline`, `changed_entities/edges`, `participant_ids`, `scene_ids`, `aliases`; non-dict rows and non-list fields FAIL per field with collection+index+id locators |
| NDSTG_LOAD | FAIL/WARN | FAIL: loader could not produce a project (or a last-resort guard caught an unexpected exception, reported with repr). WARN: one line per loader diagnostic note (excluded shard, conflict, unclassified row) |

Shipped demo verdict (recorded as fixture, data untouched): **16 PASS, 25 WARN,
15 FAIL** (headline units; `checks` = 16 PASS / 3 WARN / 2 FAIL / 0 not-run over
21 checks) — FAILs are `NDSTG_SPATIAL_ENDPOINTS` ×1 (`EDGE_SPATIAL_003` ->
`ENT_QINGLING`) and `NDSTG_DIRECTION` ×14 (all `EDGE_INT_*` state points).
PASS rises from 14 to 16 versus the first PR iteration only because two checks
(`NDSTG_EDGE_CATEGORY`, `NDSTG_CHAPTER_NUMBER`) were added explicitly; WARN/FAIL
issue counts are unchanged. WARNs are participant-without-state ×5 （高阳 in
SC_0004/0005/0007/0010/0011), location `viz_state` absence ×18, drift ×2
（高阳 T2 in SC_0001, 黄琦 T8 in SC_0004). The drift check is WARN, not FAIL,
because a scene spanning a move is legitimate when it declares
`spatially_unified: false` (SC_0002/SC_0007 do); undeclared multi-place scenes
get the candidate warning and a person judges. Likewise participant-state is
WARN: the check cannot know whether absence means "present but unchanged"
(tolerable) or "listed but never there" (wrong).

Scene-range surfaces in the panel: the rail range row (+ tooltip) shows the
scene `tick_range`; the transport readout shows only scene id + tick; chapter
labels carry per-chapter ranges, never presented as the scene range.

## Eval

`eval_slice(project, tick)`: tick defaults to the max tick record; a tick
outside `[min, max]` or an empty project raises `ValueError`, which the CLI
turns into a clean error (text) / `ok:false`+`error` (JSON), exit 1 — never a
silent `ok:true` slice. Per entity: last state point at or before the tick
(carry-forward, mirroring the panel's `ndstgStateAt` — 李薇薇 at tick 20 still
shows state_tick 5), its `location_id`, `status_tag`, `faded` = has a state
point, parseable `lifespan_ticks`, and tick > `lifespan_ticks[1]` (a
malformed lifespan sets `lifespan_note` and `faded:false` rather than
guessing). Per scene: participants with state locations from points inside
the scene range **and at or before the requested tick**; `consistent` is
`true`/`false` only when such locations exist, else `null`, with `has_state`
carrying the separate fact (no vacuous `all([])`). Unknown participants
report `has_state:false, locations:[], consistent:null`. Text is a compact
table; `--json` is the same dict on one line.

## Audit

Read-only. `audit_candidates` scans `DIR/chapter<N>_content.txt` over the
requested range with strict UTF-8: per-file decode/read failures land in
`chapter_errors` (never counted as read, never a traceback); missing numbers
are counted (`missing_count`) and enumerated up to a cap
(`missing_chapters`, first 20). Range parsing: empty directory (`:1-3`),
chapter 0 (`:0-0`), and reversed explicit ranges are usage errors (exit 2);
a bare directory enumerates the chapter files actually present.

**Exit semantics (documented choice)**: candidates never fail the run — a
successful audit exits 0 even with findings. But failures *to audit at all*
exit 1 with `ok:false`: project load failure (known names never fall back to
an empty set, so unknowns are never promoted into candidates), nonexistent
chapter directory, or zero files read over a non-empty explicit range.
Partial missing stays the `missing_count` warning field.

- **Person candidates**: 2–3-char CJK sequences starting at a common surname
  char (trailing 的了是也 filtered), plus a fixed kinship list
  （奶奶/爷爷/爸爸/妈妈/妹妹…), kept at ≥3 hits (`MIN_PERSON_HITS`), minus
  canonical names/aliases (with parenthetical bases, e.g. `青灵（青翎）` ->
  `青灵`) and minus fragments overlapping a known name. Output capped at 50
  (`PERSON_CANDIDATE_CAP`, with `person_candidates_total` alongside). On
  chapters 1–10 this surfaces 妹妹×26, 爷爷×15, 奶奶×11 — the known
  no-entity family (manual verification against the real novel directory;
  the offline tests pin the same behavior on synthetic fixtures).
- **Prop hits**: built-in word list （枪/刀/匕首/铁盒/纸条/药/绳子/手机/身份证/
  子弹； `--props a,b,c` overrides) with counts and up to 3 chapter:line hits.
  Source of the list: the brief's prop vocabulary plus the shipped data's own
  transfer objects （身份证/子弹）； deliberately small and overridable.
- **Rule lines**: lines containing 比例/规则/只有/不会/必须 (≤120 kept).
- **Event lines**: lines containing 死亡/觉醒/交易/开枪/击毙/灭口/杀死 (≤120).

Word lists are heuristics by design: substring matching over CJK text
over-generates （张纸条， 金属 appear as "person" candidates on shipped text)
and under-generates (surname-less names); the output is a checklist for a
person/agent, not a verdict. Semantic defects (a rewritten
`factual_summary`, missing family entities) surface only as candidates here —
validate deliberately does not pretend to catch them.

## Why no model tool / sub-agent

Repo rules (`AGENTS.md`) forbid deciding for the model (plan mode, todo tool,
sub-agent tool, auto-compaction): the agent already has `bash`, and
`freehand ndstg ...` is reachable from it exactly like `freehand mcp ...`.
Putting validate/eval/audit into `tool_specs` would change model-visible text,
force runtime/ changes (Python 3.9 surface), and add a decision surface the
project explicitly rejects. The skill + slash commands carry the workflow
(prose the person opts into by typing `/ndstg-...` or matching a task), hooks
carry the automation (user-configured, blockable, outside the repo), and the
CLI carries the computation. That split is the mechanism; each piece stays
removable without touching the others.

## Hooks (PR description only)

`~/.freehand/config.json` hooks receive a JSON event on stdin (`command`
only on `pre_bash`/`post_bash`; `post_turn` carries `session/cwd/status/
elapsed_s` with no command, so a path-matching `post_turn` entry can never
fire) and run via shell — **observational hooks discard stdout**: nothing a
`post_bash` hook prints reaches the model or the transcript. The PR body
therefore carries a snippet whose `post_bash` hook writes explicitly to a
user log file (`~/.freehand/ndstg-validate.log`, append, with exit code and
stderr tail, inner `timeout`), plus a modified `pre_bash` blocking variant
(stderr refusal + non-zero exit, since `hooks.py` blocks only on non-zero)
as the only form that surfaces. Nothing here is written to any user config
by this change, and hooks cannot be committed to the repo (`hooks.py` reads
user config only, by design).

## Known limitations

- Directory merge is order-dependent for duplicate ids across shards (validate
  flags the duplicate; loader does not dedupe — faithfulness over magic).
- Audit name candidates are substring heuristics (see Audit above).
- `eval` faded uses `lifespan_ticks` as recorded; a wrong lifespan shows up as
  a wrong faded flag (flagged via `lifespan_note` when unparseable), which
  validate's lifespan check is meant to catch first.
