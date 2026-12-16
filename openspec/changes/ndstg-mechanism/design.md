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

- **File `.js`**: find `window.<name> =`, take the brace-balanced object literal
  (string-aware scan), collapse JS `"..." + "..."` concatenation (the shipped
  demo wraps long strings this way), `json.loads`. Same collapse the panel
  tests already use.
- **File `.json`**: `json.loads`, then merge (below).
- **Directory**: `manifest.json` (if present) contributes `project_meta`/
  `project` and any embedded lists; then every `*.json` found recursively
  under the directory is merged exactly once (manifest excluded from the
  second pass). This covers the future `ndstg_project/` shape
  (`manifest.json + registry/ + shards/ + snapshots/`) without this change
  shipping such a directory.

Merge rules (`_merge`): dicts contribute top-level lists `ticks/scenes/
chapters/entities/edges` (extended in encounter order), the first
`project`/`project_meta` dict, and the first `schema` string; bare lists are
accepted when their first row classifies unambiguously (by `entity_id` /
`edge_id` / `scene_id`+`tick_range` / `chapter_id` / `tick`+`scene_id`).
`NdstgError` is raised only when nothing can be read or parsed (missing path,
invalid JSON, no window literal, directory with neither manifest nor shards);
shape-level defects inside parsed data never raise — they become validate
issues. Every validate failure mode funnels through `check == NDSTG_LOAD` with
exit 1 and, in JSON mode, `passed_checks: []` (claiming PASSes for unchecked
data would mislead the hooks that consume it).

## Validate checks

Each check emits one PASS line when clean, else one FAIL/WARN line per
violation with locators (`entity_id edge_id scene_id chapter_id tick`).
Exit 1 iff any FAIL; WARN-only exits 0. `--json` prints one line:
`{path, ok, counts{PASS,WARN,FAIL}, passed_checks, issues[]}`.

| ID | Level | Invariant |
|---|---|---|
| NDSTG_TICK_SEQUENCE | FAIL | tick records exist, are ints, cover [min..max] with no gaps or duplicates |
| NDSTG_DUP_ID | FAIL | entity/edge/scene/chapter ids present and unique |
| NDSTG_ENTITY_TYPE | FAIL | `entity_type ∈ {character, location, item, faction_or_rule}` |
| NDSTG_LIFESPAN | FAIL | state ticks strictly increasing; `lifespan_ticks == [min, max]` of state ticks; non-empty timeline |
| NDSTG_STATE_TICK | FAIL | every state tick has a `ticks[]` record |
| NDSTG_TICK_ENTITY | FAIL | tick `changed_entities` == state points claim both ways |
| NDSTG_TICK_EDGE | FAIL | tick `changed_edges` == edge state points both ways |
| NDSTG_SCENE_PARTITION | FAIL | scenes' `tick_range` tile the tick span seamlessly (no gap/overlap/inversion); each tick's `scene_id` range contains it |
| NDSTG_CHAPTER_UNION | FAIL | chapter `tick_range` == union of member scenes; members exist; non-empty |
| NDSTG_SOURCE_CHAPTERS | FAIL | every `scene.source_chapters` number resolves to a chapter object (`source_chapter` or id digits) |
| NDSTG_PRIMARY_LOCATION | FAIL | scene `primary_location_id` is a `location` entity |
| NDSTG_STATE_LOCATION | FAIL | state `location_id` (when present) is a `location` entity |
| NDSTG_STATE_SCENE | FAIL | state `scene_id` exists and state tick lies inside its range |
| NDSTG_PARTICIPANT_REF | FAIL | `participant_ids` all resolve to entities |
| NDSTG_PARTICIPANT_STATE | WARN | participant has ≥1 state point inside the scene range |
| NDSTG_SPATIAL_ENDPOINTS | FAIL | `spatial_topology` both ends are `location` entities |
| NDSTG_DIRECTION | FAIL | edge-level and state-level `direction ∈ {directed, undirected}` when present |
| NDSTG_VIZ | WARN | `viz_base` present; state `viz_state` present with `color` or `status_tag`; edge `viz_edge` present |
| NDSTG_LOCATION_DRIFT | WARN | state `location_id` == scene primary, unless scene declares `spatially_unified: false` |
| NDSTG_LOAD | FAIL | loader could not produce a project at all |

Shipped demo verdict (recorded as fixture, data untouched): **14 PASS, 25 WARN,
15 FAIL** — FAILs are `NDSTG_SPATIAL_ENDPOINTS` ×1 (`EDGE_SPATIAL_003` ->
`ENT_QINGLING`) and `NDSTG_DIRECTION` ×14 (all `EDGE_INT_*` state points).
WARNs are participant-without-state ×5 （高阳 in SC_0004/0005/0007/0010/0011),
location `viz_state` absence ×18, drift ×2 （高阳 T2, 黄琦 T8), plus viz_base/edge
viz gaps that are absent here — see test assertions for the exact split. The
drift check is WARN, not FAIL, because a scene spanning a move is legitimate
when it declares `spatially_unified: false` (SC_0002/SC_0007 do); undeclared
multi-place scenes get the candidate warning and a person judges. Likewise
participant-state is WARN: the check cannot know whether absence means
"present but unchanged" (tolerable) or "listed but never there" (wrong).

## Eval

`eval_slice(project, tick)`: tick defaults to the max tick record. Per entity:
last state point at or before the tick (carry-forward, mirroring the panel's
`ndstgStateAt`), its `location_id`, `status_tag`, and `faded` = has a state
point and tick > `lifespan_ticks[1]` (locations are not special-cased here —
eval reports the data's lifespan claim; the panel's anchor persistence is a
rendering rule, not a data rule). Per scene: participants with their in-range
state locations and `consistent` = every such location equals the primary.
Text is a compact table; `--json` is the same dict on one line.

## Audit

Read-only. `audit_candidates` scans `DIR/chapter<N>_content.txt` over the
requested range (missing files listed, never fatal):

- **Person candidates**: 2–3-char CJK sequences starting at a common surname
  char, plus a fixed kinship list （奶奶/爷爷/爸爸/妈妈/妹妹…), kept at ≥3 hits
  (configurable constant `MIN_PERSON_HITS`), minus canonical names/aliases
  (with parenthetical bases, e.g. `青灵（青翎）` -> `青灵`) and minus fragments
  overlapping a known name. On chapters 1–10 this surfaces 妹妹×26, 爷爷×15,
  奶奶×11 — the known no-entity family — which is the point: the agent judges,
  the tool only lists.
- **Prop hits**: built-in word list （枪/刀/匕首/铁盒/纸条/药/绳子/手机/身份证/
  子弹； `--props a,b,c` overrides) with counts and up to 3 chapter:line hits.
  Source of the list: the brief's prop vocabulary plus the shipped data's own
  transfer objects （身份证/子弹）； deliberately small and overridable.
- **Rule lines**: lines containing 比例/规则/只有/不会/必须 (≤120 kept).
- **Event lines**: lines containing 死亡/觉醒/交易/开枪/击毙/灭口/杀死 (≤120).

Audit always exits 0 (candidates are not errors) and never writes. Word lists
are heuristics by design: substring matching over CJK text over-generates
（张纸条， 金属 appear as "person" candidates on shipped text) and under-generates
(surname-less names); the output is a checklist for a person/agent, not a
verdict. Semantic defects (a rewritten `factual_summary`, missing family
entities) surface only as candidates here — validate deliberately does not
pretend to catch them.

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

`~/.freehand/config.json` hooks receive a JSON event on stdin (`command`,
`cwd`, …) and run via shell. The PR body carries a paste-ready snippet:
`post_bash` greps the command for NDSTG data paths (`ndstg-data` /
`ndstg_project`) and echoes `validate --json` failures; `post_turn` re-runs
validate as a leave-behind trace; `pre_bash` hard-blocking ships only as a
commented option because blocking edits on a WARN-heavy shipped demo would
wedge the deconstruction loop. Nothing here is written to any user config by
this change, and hooks cannot be committed to the repo (`hooks.py` reads user
config only, by design).

## Known limitations

- Directory merge is order-dependent for duplicate ids across shards (validate
  flags the duplicate; loader does not dedupe — faithfulness over magic).
- Audit name candidates are substring heuristics (see Audit above).
- `eval` faded uses `lifespan_ticks` as recorded; a wrong lifespan shows up as
  a wrong faded flag, which validate's lifespan check is meant to catch first.
