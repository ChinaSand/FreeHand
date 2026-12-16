"""NDSTG graph-data tooling behind `freehand ndstg` (validate / eval / audit).

Stdlib only. This module never becomes a model tool: the model reaches it from
bash as `freehand ndstg ...`, the same way it reaches MCP servers. It loads
either the shipped single-file demo (`window.freehandNdstgDemo = {...}` in a
.js file, long strings joined with JS `+`) or a project directory
(`manifest.json` plus `registry/` and `shards/` *.json — `snapshots/` and
hidden dirs are excluded, symlinks escaping the root are skipped, with a
loader diagnostic noted either way) into one Project dict, then checks
invariants, slices state at a tick, or lists chapter-text candidates the data
does not yet name. Audit is read-only: candidates are prompts for a person,
never errors and never automatic edits.

Never-raise contract: shape defects inside parsed data (non-list collections,
non-dict rows, unhashable ids, bool ticks, …) become validate FAILs with
locators, never tracebacks. The CLI adds a last-resort guard on top: any
unexpected exception becomes one NDSTG_LOAD FAIL carrying its repr.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

ENTITY_TYPES = ("character", "location", "item", "faction_or_rule")
EDGE_CATEGORIES = ("spatial_topology", "entity_interaction", "rule_application")
DIRECTIONS = ("directed", "undirected")
LIST_KEYS = ("ticks", "scenes", "chapters", "entities", "edges")
MAX_ISSUES = 500
AUDIT_RANGE_ENUM_CAP = 20
PERSON_CANDIDATE_CAP = 50

# Check ids in report order. A check earns a PASS line only when it actually
# ran over records it could verify; checks with nothing to verify are listed
# under `not_run` in JSON instead of claiming PASS (see _summarize).
CHECKS = (
    "NDSTG_TICK_SEQUENCE", "NDSTG_DUP_ID", "NDSTG_ENTITY_TYPE", "NDSTG_LIFESPAN",
    "NDSTG_STATE_TICK", "NDSTG_TICK_ENTITY", "NDSTG_TICK_EDGE",
    "NDSTG_SCENE_PARTITION", "NDSTG_CHAPTER_UNION", "NDSTG_SOURCE_CHAPTERS",
    "NDSTG_PRIMARY_LOCATION", "NDSTG_STATE_LOCATION", "NDSTG_STATE_SCENE",
    "NDSTG_PARTICIPANT_REF", "NDSTG_PARTICIPANT_STATE", "NDSTG_SPATIAL_ENDPOINTS",
    "NDSTG_EDGE_CATEGORY", "NDSTG_DIRECTION", "NDSTG_VIZ", "NDSTG_LOCATION_DRIFT",
    "NDSTG_CHAPTER_NUMBER", "NDSTG_LOCATION_ANCHOR", "NDSTG_CANVAS_OVERLAP",
    "NDSTG_EDGE_ENDPOINT",
)

DEFAULT_PROPS = ("枪", "刀", "匕首", "铁盒", "纸条", "药", "绳子", "手机", "身份证", "子弹")
RULE_PATTERNS = ("比例", "规则", "只有", "不会", "必须")
EVENT_WORDS = ("死亡", "觉醒", "交易", "开枪", "击毙", "灭口", "杀死")
KINSHIP = ("奶奶", "爷爷", "爸爸", "妈妈", "父亲", "母亲", "哥哥", "姐姐", "弟弟", "妹妹",
           "儿子", "女儿", "妻子", "丈夫", "孙子", "孙女")
SURNAMES = ("王李张刘陈杨黄赵周吴徐孙胡朱高林何郭马罗梁宋郑谢韩唐冯于董萧程曹袁邓许傅沈曾彭吕"
            "苏卢蒋蔡贾丁魏薛叶阎余潘杜戴夏钟汪田任姜范方石姚谭廖邹熊金陆郝孔白崔康毛邱秦江史顾"
            "侯邵孟龙万段雷钱汤尹黎易常武莫贺赖龚文")
MIN_PERSON_HITS = 3
EXCLUDED_DIR_NAMES = ("snapshots",)
# Location anchors are 176x56 cards in an 880x560 world, so centres closer than
# either bound overlap on screen. WARN (not FAIL): authored canvas_pos is a
# presentation choice; the structural checks stay FAIL-only. A new pair can
# only earn a WARN, which validate still reports and exit code still shows.
CANVAS_MIN_DX = 0.21
CANVAS_MIN_DY = 0.11


class NdstgError(Exception):
    """A project path that cannot be loaded at all (missing, unparseable)."""


# ---------------------------------------------------------------------------
# Loader
# ---------------------------------------------------------------------------

def _empty_project() -> dict[str, Any]:
    return {"schema": None, "project": {}, "ticks": [], "scenes": [],
            "chapters": [], "entities": [], "edges": [], "_loader_notes": []}


def _recognized(obj: Any) -> bool:
    return isinstance(obj, dict) and any(isinstance(obj.get(k), list) for k in LIST_KEYS)


def _classify_row(row: Any) -> str | None:
    if not isinstance(row, dict):
        return None
    if "entity_id" in row:
        return "entities"
    if "edge_id" in row:
        return "edges"
    if "scene_id" in row and "tick_range" in row:
        return "scenes"
    if "chapter_id" in row:
        return "chapters"
    if "tick" in row and "scene_id" in row:
        return "ticks"
    return None


def _merge(acc: dict[str, Any], obj: Any, source: str) -> int:
    """Fold one parsed JSON value into the accumulator; returns rows added.

    Dicts contribute named lists; bare lists classify per row. Unclassified
    or non-dict rows are never silently dropped: each lands in
    `_loader_notes` (validate turns notes into FAIL/WARN lines). Colliding
    project_meta/schema values are noted, never silently first-win.
    """
    notes: list[str] = acc["_loader_notes"]
    added = 0
    if isinstance(obj, dict):
        for key in LIST_KEYS:
            if key not in obj:
                continue
            value = obj[key]
            if not isinstance(value, list):
                notes.append(f"{source}: {key} is not a list ({type(value).__name__})")
                continue
            acc[key].extend(value)
            added += len(value)
        meta = obj.get("project_meta") or obj.get("project")
        if isinstance(meta, dict) and meta:
            if acc["project"] and acc["project"] != meta:
                notes.append(f"{source}: conflicting project_meta ignored (kept first)")
            elif not acc["project"]:
                acc["project"] = meta
        schema = obj.get("schema")
        if isinstance(schema, str) and schema:
            if acc["schema"] and acc["schema"] != schema:
                notes.append(f"{source}: conflicting schema {schema!r} ignored (kept {acc['schema']!r})")
            elif not acc["schema"]:
                acc["schema"] = schema
    elif isinstance(obj, list):
        for idx, row in enumerate(obj):
            key = _classify_row(row)
            if key is None:
                notes.append(f"{source}: bare-list row {idx} unclassified "
                             f"({type(row).__name__}), not merged")
            else:
                acc[key].append(row)
                added += 1
    else:
        notes.append(f"{source}: top-level {type(obj).__name__} carries no NDSTG lists")
    return added


def _read_text_strict(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise NdstgError(f"{path}: not valid UTF-8 ({exc})") from exc
    except OSError as exc:
        raise NdstgError(f"{path}: {exc}") from exc


def _loads(text: str, label: str) -> Any:
    try:
        return json.loads(text)
    except (ValueError, RecursionError) as exc:
        raise NdstgError(f"{label}: invalid JSON ({exc})") from exc


def _read_json(path: Path) -> Any:
    return _loads(_read_text_strict(path), str(path))


def _js_candidates(text: str) -> list[tuple[str, int]]:
    """(assignment name, object-start index) for each `window.NAME = {` at a
    statement position. String/comment decoys are skipped by scanning with
    string and comment awareness, so `window.fake =` inside a literal or a
    comment never wins."""
    out: list[tuple[str, int]] = []
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch in "\"'":
            quote = ch
            i += 1
            while i < n:
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == quote:
                    i += 1
                    break
                i += 1
            continue
        if text.startswith("//", i):
            nl = text.find("\n", i)
            i = n if nl < 0 else nl + 1
            continue
        if text.startswith("/*", i):
            end = text.find("*/", i + 2)
            i = n if end < 0 else end + 2
            continue
        if text.startswith("window.", i):
            match = re.match(r"window\.([\w$]+)\s*=\s*\{", text[i:])
            if match:
                out.append((match.group(1), i + match.group(0).index("{")))
                i += match.end()
                continue
        i += 1
    return out


def _balanced_end(text: str, start: int) -> int:
    depth, in_str, esc = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
        elif ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return i + 1
    return -1


def _js_payload(text: str) -> Any:
    """Parse the `window.NAME = {...}` assignment holding NDSTG lists. When
    several assignments exist, the one whose object carries recognized keys
    wins; exactly-one fallback applies when only one assignment parses."""
    candidates = _js_candidates(text)
    if not candidates:
        raise NdstgError("no window assignment with an object literal found")
    parsed: list[tuple[str, Any]] = []
    errors: list[str] = []
    for name, start in candidates:
        end = _balanced_end(text, start)
        if end < 0:
            errors.append(f"window.{name}: unterminated object literal")
            continue
        raw = re.sub(r'"\s*\+\s*"', "", text[start:end])
        try:
            parsed.append((name, _loads(raw, f"window.{name}")))
        except NdstgError as exc:
            errors.append(str(exc))
    recognized = [(name, obj) for name, obj in parsed if _recognized(obj)]
    if len(recognized) == 1:
        return recognized[0][1]
    if len(recognized) > 1:
        names = ", ".join(name for name, _ in recognized)
        raise NdstgError(f"ambiguous window assignments with NDSTG lists: {names}")
    if len(parsed) == 1:
        return parsed[0][1]
    detail = "; ".join(errors) if errors else "no assignment carries NDSTG lists"
    raise NdstgError(detail)


def _is_js_file(root: Path, text: str) -> bool:
    if root.suffix.lower() == ".js":
        return True
    return "window." in text and root.suffix.lower() not in (".json",)


def _dir_shards(root: Path, notes: list[str]) -> list[Path]:
    """Project shards under root: *.json outside snapshots/, hidden dirs, and
    symlinks resolving outside root. Exclusions are noted, never silent."""
    root_resolved = root.resolve()
    out: list[Path] = []
    for shard in sorted(root.rglob("*.json")):
        try:
            resolved = shard.resolve()
        except OSError:
            notes.append(f"loader: shard {shard} cannot be resolved, skipped")
            continue
        if resolved != root_resolved and root_resolved not in resolved.parents:
            notes.append(f"loader: shard {shard} resolves outside the project root, skipped")
            continue
        parts = shard.relative_to(root).parts if shard.is_relative_to(root) else shard.parts
        excluded = next((p for p in parts[:-1] if p in EXCLUDED_DIR_NAMES or p.startswith(".")), None)
        if excluded is not None:
            notes.append(f"loader: shard {shard} under excluded directory {excluded!r}, skipped")
            continue
        out.append(shard)
    return out


def load_project(path: str | Path) -> dict[str, Any]:
    """Load a .js demo file, a .json file, or a project directory into one dict.

    Directory form: `manifest.json` (if present) contributes project_meta and
    any embedded lists; then every `*.json` under `registry/` and `shards/`
    (in fact: anywhere except `snapshots/`/hidden dirs/outside-root symlinks)
    is merged once. Notes from excluded or conflicting shards ride along as
    `_loader_notes` for validate to report. Raises NdstgError when nothing
    NDSTG-shaped can be read at all."""
    root = Path(path)
    if not root.exists():
        raise NdstgError(f"no such path: {root}")
    acc = _empty_project()
    notes: list[str] = acc["_loader_notes"]
    if root.is_file():
        text = _read_text_strict(root)
        if _is_js_file(root, text):
            obj = _js_payload(text)
            _merge(acc, obj, str(root))
        else:
            _merge(acc, _loads(text, str(root)), str(root))
        if not _recognized_payload(acc):
            raise NdstgError(f"{root}: no recognized NDSTG lists (ticks/scenes/chapters/entities/edges)")
        return _finish(acc)
    manifest = root / "manifest.json"
    shards_seen: set[Path] = set()
    shard_files: list[Path] = []
    if manifest.is_file():
        shards_seen.add(manifest.resolve())
        _merge(acc, _read_json(manifest), str(manifest))
    shard_files = _dir_shards(root, notes)
    any_shard = False
    for shard in shard_files:
        if shard.resolve() in shards_seen:
            continue
        shards_seen.add(shard.resolve())
        any_shard = True
        _merge(acc, _read_json(shard), str(shard))
    if not _recognized_payload(acc):
        raise NdstgError(f"{root}: no manifest.json NDSTG lists and no usable *.json project shards")
    if any_shard and sum(len(acc[k]) for k in LIST_KEYS) == 0:
        raise NdstgError(f"{root}: shards present but contributed zero NDSTG rows")
    return _finish(acc)


def _recognized_payload(acc: dict[str, Any]) -> bool:
    return any(isinstance(acc.get(k), list) and acc[k] for k in LIST_KEYS) or \
        bool(acc.get("project")) or bool(acc.get("schema"))


def _finish(acc: dict[str, Any]) -> dict[str, Any]:
    return acc


# ---------------------------------------------------------------------------
# Shared accessors (all defensive: unhashable/wrong-type values never raise)
# ---------------------------------------------------------------------------

def _raw_rows(project: dict[str, Any], key: str) -> list[Any]:
    value = project.get(key) if isinstance(project, dict) else None
    return value if isinstance(value, list) else []


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _range(value: Any) -> tuple[int, int] | None:
    if isinstance(value, (list, tuple)) and len(value) == 2 and _is_int(value[0]) and _is_int(value[1]):
        return value[0], value[1]
    return None


def _sid(row: Any, key: str) -> str | None:
    if isinstance(row, dict) and isinstance(row.get(key), str) and row[key]:
        return row[key]
    return None


def _lookup(table: dict[str, Any], key: Any) -> Any:
    return table.get(key) if isinstance(key, str) else None


def _chapter_number(chapter: Any) -> int | None:
    if not isinstance(chapter, dict):
        return None
    if _is_int(chapter.get("source_chapter")) and chapter["source_chapter"] > 0:
        return chapter["source_chapter"]
    cid = chapter.get("chapter_id")
    if isinstance(cid, str):
        match = re.search(r"(\d+)", cid)
        if match:
            num = int(match.group(1))
            return num if num > 0 else None
    return None


def _list_field(iss: "_Issues", row: dict[str, Any], field: str, ids: dict[str, Any],
                *, required: bool = True) -> list[Any]:
    """A row's list field by contract: present-but-not-a-list is one FAIL with
    locators; absent is a FAIL when required, else []. Non-string entries in
    id lists are FAILs too (they could never resolve), reported per entry."""
    label = " ".join(f"{k}={ids[k]}" for k in ("entity_id", "edge_id", "scene_id", "chapter_id", "tick")
                     if ids.get(k) is not None)
    if field not in row or row.get(field) is None:
        if required:
            iss.add("NDSTG_COLLECTION", "FAIL", f"{field} required but missing", _loc(iss, ids, label))
        return []
    value = row[field]
    if not isinstance(value, list):
        iss.add("NDSTG_COLLECTION", "FAIL",
                f"{field} must be a list (got {type(value).__name__})", _loc(iss, ids, label))
        return []
    return value


def _loc(iss: "_Issues", ids: dict[str, Any], label: str) -> dict[str, Any]:
    return ids


def _str_entries(iss: "_Issues", values: list[Any], field: str, ids: dict[str, Any]) -> list[str]:
    out: list[str] = []
    for idx, value in enumerate(values):
        if isinstance(value, str):
            out.append(value)
        else:
            loc = dict(ids)
            loc.setdefault("index", idx)
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"{field}[{idx}] must be a string id (got {type(value).__name__}: {value!r:.60})", loc)
    return out


def _dict_rows(iss: "_Issues", rows: list[Any], collection: str) -> list[tuple[int, dict[str, Any]]]:
    out: list[tuple[int, dict[str, Any]]] = []
    for idx, row in enumerate(rows):
        if isinstance(row, dict):
            out.append((idx, row))
        else:
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"{collection}[{idx}] must be an object (got {type(row).__name__})",
                    {"collection": collection, "index": idx})
    return out


class _Issues:
    def __init__(self) -> None:
        self.items: list[dict[str, Any]] = []

    def add(self, check: str, level: str, message: str, loc: dict[str, Any] | None = None, **kw: Any) -> None:
        if len(self.items) >= MAX_ISSUES:
            return
        issue: dict[str, Any] = {"check": check, "level": level, "message": message}
        merged = dict(loc or {})
        merged.update(kw)
        for key, value in merged.items():
            if value is not None:
                issue[key] = value
        self.items.append(issue)


def _summarize(issues: list[dict[str, Any]], ran: set[str]) -> dict[str, Any]:
    """Counts units (documented): `checks` counts CHECKS groups (PASS = ran
    clean, WARN = ran with only WARNs, FAIL = ran with ≥1 FAIL, not_run =
    never ran over verifiable records); `issues` counts individual issue
    lines by level. Text mode prints issues-counts exactly as before
    (14 PASS / 25 WARN / 15 FAIL on shipped data is issues-based for
    WARN/FAIL with PASS counting clean checks — see design.md)."""
    by_check: dict[str, list[dict[str, Any]]] = {}
    for issue in issues:
        by_check.setdefault(issue["check"], []).append(issue)
    passed = [c for c in CHECKS if c in ran and c not in by_check]
    warned_checks = [c for c in CHECKS if c in ran and c in by_check
                     and all(i["level"] == "WARN" for i in by_check[c])]
    failed_checks = [c for c in CHECKS if c in by_check
                     and any(i["level"] == "FAIL" for i in by_check[c])]
    not_run = [c for c in CHECKS if c not in ran and c not in by_check]
    issue_warn = sum(1 for i in issues if i["level"] == "WARN")
    issue_fail = sum(1 for i in issues if i["level"] == "FAIL")
    return {
        "checks": {"PASS": len(passed), "WARN": len(warned_checks),
                   "FAIL": len(failed_checks), "not_run": len(not_run)},
        "issues": {"WARN": issue_warn, "FAIL": issue_fail},
        # Legacy headline kept for text output and shipped-fixture stability:
        # PASS counts clean checks; WARN/FAIL count issue lines.
        "PASS": len(passed), "WARN": issue_warn, "FAIL": issue_fail,
        "passed_checks": passed, "warned_checks": warned_checks,
        "failed_checks": failed_checks, "not_run_checks": not_run,
    }


# ---------------------------------------------------------------------------
# validate
# ---------------------------------------------------------------------------

def validate_project(project: dict[str, Any]) -> list[dict[str, Any]]:
    """Every structural invariant, as issue dicts. Never raises on bad shapes:
    malformed rows/collections become FAIL issues with locators."""
    iss = _Issues()
    if not isinstance(project, dict):
        iss.add("NDSTG_COLLECTION", "FAIL", f"project must be an object (got {type(project).__name__})")
        return iss.items
    for key in LIST_KEYS:
        if key in project and project[key] is not None and not isinstance(project[key], list):
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"top-level {key} must be a list (got {type(project[key]).__name__})",
                    {"collection": key})
    for note in (project.get("_loader_notes") or []):
        if isinstance(note, str):
            iss.add("NDSTG_LOAD", "WARN", f"loader note: {note}")

    tick_rows = _raw_rows(project, "ticks")
    scene_rows = _raw_rows(project, "scenes")
    chapter_rows = _raw_rows(project, "chapters")
    entity_rows = _raw_rows(project, "entities")
    edge_rows = _raw_rows(project, "edges")

    ticks_idx = _dict_rows(iss, tick_rows, "ticks")
    scenes_idx = _dict_rows(iss, scene_rows, "scenes")
    chapters_idx = _dict_rows(iss, chapter_rows, "chapters")
    entities_idx = _dict_rows(iss, entity_rows, "entities")
    edges_idx = _dict_rows(iss, edge_rows, "edges")

    ran: set[str] = set()

    # --- tick sequence: Counter dups; gaps by interval arithmetic (O(n log n)) ---
    ran.add("NDSTG_TICK_SEQUENCE")
    if not ticks_idx:
        iss.add("NDSTG_TICK_SEQUENCE", "FAIL", "no tick records")
    tick_vals: list[Any] = []
    for _idx, row in ticks_idx:
        val = row.get("tick")
        tick_vals.append(val)
        if not _is_int(val):
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL",
                    f"tick record without an integer tick: {val!r}",
                    {"tick": val if _is_int(val) else None})
    int_ticks = [v for v in tick_vals if _is_int(v)]
    tick_set = set(int_ticks)
    if int_ticks:
        counts = Counter(int_ticks)
        for dup in sorted(v for v, n in counts.items() if n > 1):
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL", f"duplicate tick {dup} ({counts[dup]} rows)", {"tick": dup})
        present = sorted(tick_set)
        gap_ranges: list[tuple[int, int]] = []
        for a, b in zip(present, present[1:]):
            if b > a + 1:
                gap_ranges.append((a + 1, b - 1))
        total_missing = sum(hi - lo + 1 for lo, hi in gap_ranges)
        if gap_ranges:
            shown = ", ".join(f"{lo}-{hi}" if lo != hi else str(lo) for lo, hi in gap_ranges[:5])
            extra = f" (+{len(gap_ranges) - 5} more ranges)" if len(gap_ranges) > 5 else ""
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL",
                    f"missing {total_missing} tick(s) in {len(gap_ranges)} range(s): {shown}{extra}")

    # --- duplicate / missing string ids ---
    if entities_idx or edges_idx or scenes_idx or chapters_idx:
        ran.add("NDSTG_DUP_ID")
    id_fields = (("entities", entities_idx, "entity_id"), ("edges", edges_idx, "edge_id"),
                 ("scenes", scenes_idx, "scene_id"), ("chapters", chapters_idx, "chapter_id"))
    for coll, indexed, id_key in id_fields:
        seen: Counter[str] = Counter()
        for idx, row in indexed:
            rid = _sid(row, id_key)
            if rid is None:
                iss.add("NDSTG_DUP_ID", "FAIL", f"{coll}[{idx}] row without a string {id_key}",
                        {"collection": coll, "index": idx})
            else:
                seen[rid] += 1
        for rid, n in sorted(seen.items()):
            if n > 1:
                iss.add("NDSTG_DUP_ID", "FAIL", f"duplicate {id_key} {rid} ({n} rows)",
                        {id_key: rid})

    entity_by_id: dict[str, dict[str, Any]] = {}
    for _idx, row in entities_idx:
        eid = _sid(row, "entity_id")
        if eid and eid not in entity_by_id:
            entity_by_id[eid] = row
    edge_by_id: dict[str, dict[str, Any]] = {}
    for _idx, row in edges_idx:
        gid = _sid(row, "edge_id")
        if gid and gid not in edge_by_id:
            edge_by_id[gid] = row
    scene_by_id: dict[str, dict[str, Any]] = {}
    for _idx, row in scenes_idx:
        sid = _sid(row, "scene_id")
        if sid and sid not in scene_by_id:
            scene_by_id[sid] = row

    # --- per-entity: type, lifespan, viz_base, timeline normalization ---
    if entities_idx:
        ran.add("NDSTG_ENTITY_TYPE")
    timelines: dict[str, list[tuple[int, dict[str, Any]]]] = {}
    for eidx, entity in entities_idx:
        eid = _sid(entity, "entity_id") or f"entities[{eidx}]"
        loc = {"entity_id": eid}
        if entity.get("entity_type") not in ENTITY_TYPES:
            iss.add("NDSTG_ENTITY_TYPE", "FAIL",
                    f"entity_type {entity.get('entity_type')!r} not in {ENTITY_TYPES}", loc)
        raw_tl = entity.get("state_timeline")
        if raw_tl is None or not isinstance(raw_tl, list):
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"state_timeline must be a list (got {type(raw_tl).__name__ if raw_tl is not None else 'missing'})",
                    {**loc, "collection": "state_timeline"})
            tl: list[tuple[int, dict[str, Any]]] = []
        else:
            tl = []
            for sidx, state in enumerate(raw_tl):
                if isinstance(state, dict):
                    tl.append((sidx, state))
                else:
                    iss.add("NDSTG_COLLECTION", "FAIL",
                            f"state_timeline[{sidx}] must be an object (got {type(state).__name__})",
                            {**loc, "collection": "state_timeline", "index": sidx})
        timelines[eid] = tl
        aliases = entity.get("aliases")
        if aliases is not None and not isinstance(aliases, list):
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"aliases must be a list (got {type(aliases).__name__})",
                    {**loc, "collection": "aliases"})
        state_ticks = [s.get("tick") for _i, s in tl]
        life = _range(entity.get("lifespan_ticks"))
        if not tl:
            iss.add("NDSTG_LIFESPAN", "FAIL", "entity has no state_timeline points", loc)
        elif not all(_is_int(v) for v in state_ticks):
            iss.add("NDSTG_LIFESPAN", "FAIL", "state point without an integer tick", loc)
        elif state_ticks != sorted(set(state_ticks)):
            iss.add("NDSTG_LIFESPAN", "FAIL",
                    f"state ticks not strictly increasing: {state_ticks}", loc)
        if life is None:
            iss.add("NDSTG_LIFESPAN", "FAIL",
                    f"lifespan_ticks {entity.get('lifespan_ticks')!r} is not an [int, int] range", loc)
        elif state_ticks and all(_is_int(v) for v in state_ticks):
            if life[0] != min(state_ticks) or life[1] != max(state_ticks):
                iss.add("NDSTG_LIFESPAN", "FAIL",
                        f"lifespan {list(life)} != state extremes [{min(state_ticks)}, {max(state_ticks)}]", loc)
        if not isinstance(entity.get("viz_base"), dict):
            iss.add("NDSTG_VIZ", "WARN", "entity has no viz_base", loc)
    if entities_idx:
        ran.update({"NDSTG_LIFESPAN", "NDSTG_VIZ"})

    # --- state points: tick record, scene, location, viz, drift ---
    # Honest PASS: STATE_TICK verifies only against tick records, DRIFT only
    # against scenes; without those companions they are not-run, not PASS.
    if entities_idx:
        ran.update({"NDSTG_STATE_LOCATION", "NDSTG_STATE_SCENE"})
        if tick_set:
            ran.add("NDSTG_STATE_TICK")
        if scene_by_id:
            ran.add("NDSTG_LOCATION_DRIFT")
    for eid, tl in timelines.items():
        for _sidx, state in tl:
            tick = state.get("tick")
            sloc: dict[str, Any] = {"entity_id": eid}
            if isinstance(state.get("scene_id"), str):
                sloc["scene_id"] = state["scene_id"]
            if _is_int(tick):
                sloc["tick"] = tick
            if _is_int(tick) and tick_set and tick not in tick_set:
                iss.add("NDSTG_STATE_TICK", "FAIL", "state tick has no ticks[] record", sloc)
            scene = _lookup(scene_by_id, state.get("scene_id"))
            rng = _range(scene.get("tick_range")) if isinstance(scene, dict) else None
            if scene is None:
                iss.add("NDSTG_STATE_SCENE", "FAIL",
                        f"state scene_id {state.get('scene_id')!r} is not a known scene", sloc)
            elif rng is not None and _is_int(tick) and not rng[0] <= tick <= rng[1]:
                iss.add("NDSTG_STATE_SCENE", "FAIL",
                        f"state tick {tick} outside scene range {list(rng)}", sloc)
            loc_id = state.get("location_id")
            if loc_id is None:
                iss.add("NDSTG_STATE_LOCATION", "FAIL", "state point missing location_id", sloc)
            else:
                loc_ent = _lookup(entity_by_id, loc_id)
                if loc_ent is None or loc_ent.get("entity_type") != "location":
                    iss.add("NDSTG_STATE_LOCATION", "FAIL",
                            f"location_id {loc_id!r} is not a location entity", sloc)
            viz = state.get("viz_state")
            if not isinstance(viz, dict):
                iss.add("NDSTG_VIZ", "WARN", "state point has no viz_state", sloc)
            else:
                if "color" in viz and not isinstance(viz["color"], str):
                    iss.add("NDSTG_VIZ", "WARN", f"viz_state.color must be a string (got {viz['color']!r})", sloc)
                if "status_tag" in viz and not isinstance(viz["status_tag"], str):
                    iss.add("NDSTG_VIZ", "WARN",
                            f"viz_state.status_tag must be a string (got {viz['status_tag']!r})", sloc)
                if "color" not in viz and "status_tag" not in viz:
                    iss.add("NDSTG_VIZ", "WARN", "viz_state has neither color nor status_tag", sloc)
            if (isinstance(scene, dict) and isinstance(loc_id, str) and loc_id
                    and scene.get("spatially_unified") is not False
                    and loc_id != scene.get("primary_location_id")):
                iss.add("NDSTG_LOCATION_DRIFT", "WARN",
                        f"state location {loc_id} != scene primary {scene.get('primary_location_id')!r}", sloc)

    # --- location anchors appear no later than their first referencing state ---
    # A location entity exists (renders as a permanent anchor, clusters members)
    # from its first state tick; a state pointing at a place whose first state
    # is later would cluster around an anchor that has not appeared yet. FAIL:
    # like STATE_LOCATION, this is a structural referential defect, not taste.
    if entities_idx:
        ran.add("NDSTG_LOCATION_ANCHOR")
    first_state_tick: dict[str, int] = {}
    for eid, tl in timelines.items():
        ticks = [s.get("tick") for _i, s in tl if _is_int(s.get("tick"))]
        if ticks:
            first_state_tick[eid] = min(ticks)
    for eid, tl in timelines.items():
        for _sidx, state in tl:
            tick = state.get("tick")
            loc_id = state.get("location_id")
            if not (_is_int(tick) and isinstance(loc_id, str)):
                continue
            debut = first_state_tick.get(loc_id)
            if debut is not None and debut > tick:
                iss.add("NDSTG_LOCATION_ANCHOR", "FAIL",
                        f"state references {loc_id!r} before its first state (tick {debut})",
                        {"entity_id": eid, "tick": tick})

    # --- location canvas_pos overlap (WARN: presentation, see thresholds) ---
    if entities_idx:
        loc_positions: list[tuple[str, float, float]] = []
        for _eidx, entity in entities_idx:
            if entity.get("entity_type") != "location":
                continue
            eid = _sid(entity, "entity_id")
            viz = entity.get("viz_base")
            pos = viz.get("canvas_pos") if isinstance(viz, dict) else None
            if eid and isinstance(pos, dict) and isinstance(pos.get("x"), (int, float)) \
                    and isinstance(pos.get("y"), (int, float)):
                loc_positions.append((eid, float(pos["x"]), float(pos["y"])))
        if loc_positions:
            ran.add("NDSTG_CANVAS_OVERLAP")
            for i in range(len(loc_positions)):
                for j in range(i + 1, len(loc_positions)):
                    a_id, ax, ay = loc_positions[i]
                    b_id, bx, by = loc_positions[j]
                    if abs(ax - bx) < CANVAS_MIN_DX and abs(ay - by) < CANVAS_MIN_DY:
                        iss.add("NDSTG_CANVAS_OVERLAP", "WARN",
                                f"location anchors {a_id} and {b_id} overlap "
                                f"(dx={abs(ax - bx):.2f} dy={abs(ay - by):.2f} < "
                                f"{CANVAS_MIN_DX}/{CANVAS_MIN_DY})",
                                {"entity_id": a_id})

    # --- tick <-> state bidirection (normalized changed_* lists) ---
    if ticks_idx:
        ran.update({"NDSTG_TICK_ENTITY", "NDSTG_TICK_EDGE"})
    claimed_e: set[tuple[int, str]] = set()
    claimed_g: set[tuple[int, str]] = set()
    for _tidx, tick_row in ticks_idx:
        tval = tick_row.get("tick")
        tloc: dict[str, Any] = {"tick": tval} if _is_int(tval) else {}
        for field, sink in (("changed_entities", claimed_e), ("changed_edges", claimed_g)):
            vals = _list_field(iss, tick_row, field, tloc, required=True)
            for entry in _str_entries(iss, vals, field, tloc):
                if _is_int(tval):
                    sink.add((tval, entry))
        # tick.scene_id: required, must resolve (dangling tick scenes FAIL).
        tscene = tick_row.get("scene_id")
        if not isinstance(tscene, str) or _lookup(scene_by_id, tscene) is None:
            iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                    f"tick {tval!r} scene_id {tscene!r} is not a known scene", tloc)
    actual_e: set[tuple[int, str]] = set()
    for eid, tl in timelines.items():
        for _i, s in tl:
            if _is_int(s.get("tick")) and _sid({"entity_id": eid}, "entity_id"):
                actual_e.add((s["tick"], eid))
    edge_timelines: dict[str, list[tuple[int, dict[str, Any]]]] = {}
    actual_g: set[tuple[int, str]] = set()
    for gidx, edge in edges_idx:
        gid = _sid(edge, "edge_id") or f"edges[{gidx}]"
        raw_tl = edge.get("state_timeline")
        etl: list[tuple[int, dict[str, Any]]] = []
        if raw_tl is None or not isinstance(raw_tl, list):
            iss.add("NDSTG_COLLECTION", "FAIL",
                    f"state_timeline must be a list (got {type(raw_tl).__name__ if raw_tl is not None else 'missing'})",
                    {"edge_id": gid, "collection": "state_timeline"})
        else:
            for sidx, state in enumerate(raw_tl):
                if isinstance(state, dict):
                    etl.append((sidx, state))
                    if _is_int(state.get("tick")):
                        actual_g.add((state["tick"], gid))
                else:
                    iss.add("NDSTG_COLLECTION", "FAIL",
                            f"state_timeline[{sidx}] must be an object (got {type(state).__name__})",
                            {"edge_id": gid, "collection": "state_timeline", "index": sidx})
        edge_timelines[gid] = etl
    for tick, eid in sorted(claimed_e - actual_e):
        iss.add("NDSTG_TICK_ENTITY", "FAIL",
                "tick claims changed entity with no state point", {"tick": tick, "entity_id": eid})
    for tick, eid in sorted(actual_e - claimed_e):
        iss.add("NDSTG_TICK_ENTITY", "FAIL",
                "state point not claimed by its tick changed_entities", {"tick": tick, "entity_id": eid})
    for tick, gid in sorted(claimed_g - actual_g):
        iss.add("NDSTG_TICK_EDGE", "FAIL",
                "tick claims changed edge with no state point", {"tick": tick, "edge_id": gid})
    for tick, gid in sorted(actual_g - claimed_g):
        iss.add("NDSTG_TICK_EDGE", "FAIL",
                "edge state point not claimed by its tick changed_edges", {"tick": tick, "edge_id": gid})

    # --- scene partition (FAIL, never vacuous PASS, when ticks exist) ---
    if int_ticks:
        ran.add("NDSTG_SCENE_PARTITION")
        expected = min(int_ticks)
        ordered = sorted((( _range(s.get("tick_range")), _sid(s, "scene_id") or "", s)
                          for _i, s in scenes_idx if _range(s.get("tick_range"))),
                         key=lambda t: (t[0][0], t[1]))
        for _i, scene in scenes_idx:
            if _range(scene.get("tick_range")) is None:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"tick_range {scene.get('tick_range')!r} is not an [int, int] range",
                        {"scene_id": _sid(scene, "scene_id")})
        for rng, sid, _scene in ordered:
            lo, hi = rng
            if hi < lo:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL", f"tick_range {list(rng)} is inverted",
                        {"scene_id": sid})
            elif lo != expected:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"scene starts at {lo}, expected {expected} (gap or overlap)", {"scene_id": sid})
            expected = max(expected, hi + 1)
        if ordered and expected != max(int_ticks) + 1:
            iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                    f"scenes end at {expected - 1}, ticks end at {max(int_ticks)}")
        if not ordered:
            iss.add("NDSTG_SCENE_PARTITION", "FAIL", "no scenes with a valid tick_range cover the ticks")
        for _tidx, tick_row in ticks_idx:
            scene = _lookup(scene_by_id, tick_row.get("scene_id"))
            rng = _range(scene.get("tick_range")) if isinstance(scene, dict) else None
            if (isinstance(scene, dict) and rng is not None and _is_int(tick_row.get("tick"))
                    and not rng[0] <= tick_row["tick"] <= rng[1]):
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"tick {tick_row['tick']} assigned to scene {scene.get('scene_id')} "
                        f"outside its range {list(rng)}",
                        {"tick": tick_row["tick"], "scene_id": scene.get("scene_id")})
    else:
        iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                "no integer ticks: scene partition cannot be verified")

    # --- chapters: union, numbering, source resolution ---
    if chapters_idx:
        ran.add("NDSTG_CHAPTER_UNION")
    chapter_nums: dict[int, str] = {}
    for cidx, chapter in chapters_idx:
        cid = _sid(chapter, "chapter_id") or f"chapters[{cidx}]"
        num = _chapter_number(chapter)
        if num is None:
            iss.add("NDSTG_CHAPTER_NUMBER", "FAIL",
                    "chapter resolves no number (need source_chapter > 0 or digits in chapter_id)",
                    {"chapter_id": cid})
        elif num in chapter_nums:
            iss.add("NDSTG_CHAPTER_NUMBER", "FAIL",
                    f"chapter number {num} duplicates {chapter_nums[num]}", {"chapter_id": cid})
        else:
            chapter_nums[num] = cid
    if chapters_idx:
        ran.add("NDSTG_CHAPTER_NUMBER")
    for _cidx, chapter in chapters_idx:
        cid = _sid(chapter, "chapter_id") or "?"
        member_ids = _list_field(iss, chapter, "scene_ids", {"chapter_id": cid}, required=True)
        member_strs = _str_entries(iss, member_ids, "scene_ids", {"chapter_id": cid})
        ranges = []
        for sid in member_strs:
            member = _lookup(scene_by_id, sid)
            if member is None:
                iss.add("NDSTG_CHAPTER_UNION", "FAIL", f"chapter lists unknown scene {sid!r}",
                        {"chapter_id": cid})
            elif _range(member.get("tick_range")):
                ranges.append(_range(member.get("tick_range")))
        crng = _range(chapter.get("tick_range"))
        if not member_strs and not member_ids:
            iss.add("NDSTG_CHAPTER_UNION", "FAIL", "chapter has no member scenes", {"chapter_id": cid})
        elif crng is None:
            iss.add("NDSTG_CHAPTER_UNION", "FAIL",
                    f"tick_range {chapter.get('tick_range')!r} is not an [int, int] range",
                    {"chapter_id": cid})
        elif ranges and crng != (min(r[0] for r in ranges), max(r[1] for r in ranges)):
            iss.add("NDSTG_CHAPTER_UNION", "FAIL",
                    f"chapter range {list(crng)} != member scene union "
                    f"{[min(r[0] for r in ranges), max(r[1] for r in ranges)]}", {"chapter_id": cid})
    if scenes_idx:
        ran.add("NDSTG_SOURCE_CHAPTERS")
    for _sidx, scene in scenes_idx:
        sid = _sid(scene, "scene_id") or "?"
        srcs = scene.get("source_chapters")
        if srcs is None:
            continue
        if not isinstance(srcs, list):
            iss.add("NDSTG_SOURCE_CHAPTERS", "FAIL", f"source_chapters {srcs!r} is not a list",
                    {"scene_id": sid})
            continue
        for num in srcs:
            if not _is_int(num) or num <= 0 or num not in chapter_nums:
                iss.add("NDSTG_SOURCE_CHAPTERS", "FAIL",
                        f"source_chapters entry {num!r} has no chapter object", {"scene_id": sid})

    # --- scene primary + participants ---
    if scenes_idx:
        ran.update({"NDSTG_PRIMARY_LOCATION", "NDSTG_PARTICIPANT_REF", "NDSTG_PARTICIPANT_STATE"})
    for _sidx, scene in scenes_idx:
        sid = _sid(scene, "scene_id") or "?"
        rng = _range(scene.get("tick_range"))
        primary = _lookup(entity_by_id, scene.get("primary_location_id"))
        if primary is None or primary.get("entity_type") != "location":
            iss.add("NDSTG_PRIMARY_LOCATION", "FAIL",
                    f"primary_location_id {scene.get('primary_location_id')!r} is not a location entity",
                    {"scene_id": sid})
        participants = _list_field(iss, scene, "participant_ids", {"scene_id": sid}, required=True)
        for pid in _str_entries(iss, participants, "participant_ids", {"scene_id": sid}):
            person = _lookup(entity_by_id, pid)
            if person is None:
                iss.add("NDSTG_PARTICIPANT_REF", "FAIL", f"participant {pid!r} is not a known entity",
                        {"scene_id": sid, "entity_id": pid})
            elif rng is not None:
                ptl = timelines.get(pid) or []
                if not any(_is_int(s.get("tick")) and rng[0] <= s["tick"] <= rng[1] for _i, s in ptl):
                    iss.add("NDSTG_PARTICIPANT_STATE", "WARN",
                            "participant has no state point inside the scene range "
                            "(candidate: unchanged presence or never present — judge)",
                            {"scene_id": sid, "entity_id": pid})

    # --- edges: category enum, spatial endpoints, direction enum, viz ---
    if edges_idx:
        ran.update({"NDSTG_EDGE_CATEGORY", "NDSTG_SPATIAL_ENDPOINTS", "NDSTG_DIRECTION", "NDSTG_VIZ"})
    for _gidx, edge in edges_idx:
        gid = _sid(edge, "edge_id") or "?"
        category = edge.get("edge_category")
        if category not in EDGE_CATEGORIES:
            iss.add("NDSTG_EDGE_CATEGORY", "FAIL",
                    f"edge_category {category!r} not in {EDGE_CATEGORIES}", {"edge_id": gid})
        if category == "spatial_topology":
            for end in ("source_id", "target_id"):
                node = _lookup(entity_by_id, edge.get(end))
                if node is None or node.get("entity_type") != "location":
                    iss.add("NDSTG_SPATIAL_ENDPOINTS", "FAIL",
                            f"spatial_topology {end} {edge.get(end)!r} is not a location entity",
                            {"edge_id": gid,
                             "entity_id": edge.get(end) if isinstance(edge.get(end), str) else None})
        if not isinstance(edge.get("viz_edge"), dict):
            iss.add("NDSTG_VIZ", "WARN", "edge has no viz_edge", {"edge_id": gid})
        # Direction is OPTIONAL: absent everywhere means "direction not
        # declared" (the check still ran over present values; if none are
        # present it claims assessed-absent, not verified, in JSON via ran
        # only when at least one direction value exists — see below).
        directions: list[tuple[int | None, Any]] = []
        if edge.get("direction") is not None:
            directions.append((None, edge.get("direction")))
        for _i, state in edge_timelines.get(gid) or []:
            if state.get("direction") is not None:
                directions.append((state.get("tick") if _is_int(state.get("tick")) else None,
                                   state["direction"]))
        for tick, value in directions:
            if value not in DIRECTIONS:
                iss.add("NDSTG_DIRECTION", "FAIL",
                        f"direction {value!r} not in {DIRECTIONS}",
                        {"edge_id": gid, "tick": tick})
        # Endpoint presence: an edge state at tick T needs both endpoints
        # inside their lifespans at T (carry-forward counts). Outside means
        # the curve would join a node that is not on stage — a structural
        # lie, so FAIL. Retrospective facts (identity reveals about the
        # dead) must carry "retrospective": true on the state to be exempt;
        # the renderer then styles them faded-at-birth instead of live.
        for _i, estate in edge_timelines.get(gid) or []:
            etick = estate.get("tick")
            if not _is_int(etick) or estate.get("retrospective") is True:
                continue
            for end in ("source_id", "target_id"):
                epid = edge.get(end)
                if not isinstance(epid, str) or epid not in first_state_tick:
                    continue
                lo_e = first_state_tick[epid]
                hi_e = max(s.get("tick") for _j, s in timelines.get(epid, []) if _is_int(s.get("tick")))
                if not lo_e <= etick <= hi_e:
                    iss.add("NDSTG_EDGE_ENDPOINT", "FAIL",
                            f"edge endpoint {end} {epid!r} not present at tick {etick} "
                            f"(lifespan {lo_e}-{hi_e} intro tick)",
                            {"edge_id": gid, "entity_id": epid, "tick": etick})
    if edges_idx:
        ran.add("NDSTG_EDGE_ENDPOINT")
    # Direction verified only if some direction value was present to check.
    has_direction = any(
        e.get("direction") is not None or any(
            s.get("direction") is not None
            for _i, s in (edge_timelines.get(_sid(e, "edge_id") or "") or []))
        for _i, e in edges_idx)
    if edges_idx and not has_direction:
        ran.discard("NDSTG_DIRECTION")

    # Cap: truncate with one summary issue so huge corrupt inputs stay fast.
    if len(iss.items) >= MAX_ISSUES:
        iss.items = iss.items[:MAX_ISSUES - 1] + [{
            "check": "NDSTG_COLLECTION", "level": "FAIL",
            "message": f"issue cap {MAX_ISSUES} reached; further violations suppressed"}]

    summary = _summarize(iss.items, ran)
    # Attach the summary for cmd_validate via a sentinel-free channel:
    # validate_project returns only issues (public contract); cmd_validate
    # recomputes `ran` conservatively below.
    validate_project.last_ran = ran  # type: ignore[attr-defined]
    validate_project.last_summary = summary  # type: ignore[attr-defined]
    return iss.items


def _issue_line(issue: dict[str, Any]) -> str:
    parts = []
    for key in ("entity_id", "edge_id", "scene_id", "chapter_id", "tick", "collection", "index"):
        if issue.get(key) is not None:
            parts.append(f"{key}={issue[key]}")
    head = f"{issue['level']} [{issue['check']}]"
    loc = " ".join(parts)
    return f"{head} {loc}: {issue['message']}" if loc else f"{head} {issue['message']}"


def cmd_validate(path: str, as_json: bool, out: Any = None) -> int:
    out = out or sys.stdout
    try:
        project = load_project(path)
        issues = validate_project(project)
        ran = getattr(validate_project, "last_ran", set()) or set()
    except NdstgError as exc:
        issues = [{"check": "NDSTG_LOAD", "level": "FAIL", "message": str(exc)}]
        ran = set()
    except Exception as exc:  # last-resort: never leak a traceback from validate
        issues = [{"check": "NDSTG_LOAD", "level": "FAIL",
                   "message": f"internal error while validating: {exc!r}"}]
        ran = set()
    load_failed = any(i["check"] == "NDSTG_LOAD" and i["level"] == "FAIL" for i in issues)
    summary = _summarize(issues, set()) if load_failed else _summarize(issues, ran)
    if load_failed:
        summary["PASS"] = 0
        summary["passed_checks"] = []
    if as_json:
        payload = {"path": str(path), "ok": summary["FAIL"] == 0, "counts": summary,
                   "passed_checks": summary["passed_checks"],
                   "warned_checks": summary["warned_checks"],
                   "failed_checks": summary["failed_checks"],
                   "not_run_checks": summary["not_run_checks"],
                   "issues": issues}
        print(json.dumps(payload, ensure_ascii=False), file=out)
    else:
        if load_failed:
            for issue in issues:
                print(_issue_line(issue), file=out)
        else:
            shown: set[str] = set()
            for check in CHECKS:
                group = [i for i in issues if i["check"] == check]
                if check in summary["passed_checks"]:
                    print(f"PASS [{check}]", file=out)
                elif group:
                    shown.add(check)
                    for issue in group:
                        print(_issue_line(issue), file=out)
                else:
                    print(f"SKIP [{check}] not run (no verifiable records)", file=out)
            for issue in issues:
                if issue["check"] not in shown and issue["check"] not in CHECKS:
                    print(_issue_line(issue), file=out)
        print(f"{path}: {summary['PASS']} PASS, {summary['WARN']} WARN, {summary['FAIL']} FAIL", file=out)
    return 1 if summary["FAIL"] else 0


# ---------------------------------------------------------------------------
# eval
# ---------------------------------------------------------------------------

def _timeline_of(row: dict[str, Any]) -> list[dict[str, Any]]:
    raw = row.get("state_timeline")
    if not isinstance(raw, list):
        return []
    return [s for s in raw if isinstance(s, dict) and _is_int(s.get("tick"))]


def eval_slice(project: dict[str, Any], tick: int | None = None) -> dict[str, Any]:
    """State carry-forward slice at one tick. Raises ValueError for an empty
    project or a tick outside [min, max]; callers turn that into a clean
    error (text) or ok:false (JSON). Participant locations are those of
    state points with tick <= requested tick inside the scene range; when a
    participant has none of those, `consistent` is null (not vacuously
    true) and `has_state` carries the separate fact."""
    if not isinstance(project, dict):
        raise ValueError(f"project must be an object (got {type(project).__name__})")
    entities = [e for e in _raw_rows(project, "entities") if isinstance(e, dict)]
    scenes = [s for s in _raw_rows(project, "scenes") if isinstance(s, dict)]
    int_ticks = [t["tick"] for t in _raw_rows(project, "ticks")
                 if isinstance(t, dict) and _is_int(t.get("tick"))]
    if not int_ticks:
        raise ValueError("no integer ticks: cannot slice an empty project")
    lo_tick, max_tick = min(int_ticks), max(int_ticks)
    at = max_tick if tick is None else tick
    if not _is_int(at):
        raise ValueError(f"tick must be an integer (got {at!r})")
    if at < lo_tick or at > max_tick:
        raise ValueError(f"tick {at} outside [{lo_tick}, {max_tick}]")
    rows = []
    for entity in entities:
        eid = _sid(entity, "entity_id") or "?"
        timeline = sorted(_timeline_of(entity), key=lambda s: s["tick"])
        current = next((s for s in reversed(timeline) if s["tick"] <= at), None)
        life = _range(entity.get("lifespan_ticks"))
        life_note = (f"lifespan_ticks {entity.get('lifespan_ticks')!r} is not an [int, int] range"
                     if life is None else None)
        faded = bool(current is not None and life is not None and at > life[1])
        # "carried": the shown state is an old point presented as current.
        # Callers must not read it as freshly observed at `at`.
        carried = bool(current is not None and not faded and current.get("tick") != at)
        status = "faded" if faded else ("carried" if carried else ("active" if current else "not-yet"))
        viz = current.get("viz_state") if current and isinstance(current.get("viz_state"), dict) else {}
        rows.append({"entity_id": eid, "canonical_name": entity.get("canonical_name"),
                     "entity_type": entity.get("entity_type"),
                     "state_tick": current.get("tick") if current else None,
                     "scene_id": current.get("scene_id") if current else None,
                     "location_id": current.get("location_id") if current else None,
                     "status_tag": viz.get("status_tag") if isinstance(viz.get("status_tag"), str) else None,
                     "status": status, "faded": faded, "carried": carried,
                     "lifespan_note": life_note})
    rows.sort(key=lambda r: r["entity_id"])

    def _scene_sort(scene: dict[str, Any]) -> tuple[int, str]:
        rng = _range(scene.get("tick_range"))
        return (rng[0] if rng else 0, _sid(scene, "scene_id") or "")

    scene_at = None
    scene_rows = []
    entity_by_id: dict[str, dict[str, Any]] = {}
    for e in entities:
        eid = _sid(e, "entity_id")
        if eid and eid not in entity_by_id:
            entity_by_id[eid] = e
    for scene in sorted(scenes, key=_scene_sort):
        sid = _sid(scene, "scene_id") or "?"
        rng = _range(scene.get("tick_range"))
        if rng and rng[0] <= at <= rng[1] and scene_at is None:
            scene_at = sid
        part_rows = []
        raw_participants = scene.get("participant_ids")
        participants = raw_participants if isinstance(raw_participants, list) else []
        for pid in participants:
            if not isinstance(pid, str):
                part_rows.append({"entity_id": pid if isinstance(pid, str) else repr(pid),
                                  "has_state": False, "locations": [], "consistent": None})
                continue
            person = entity_by_id.get(pid)
            if person is None:
                part_rows.append({"entity_id": pid, "has_state": False,
                                  "locations": [], "consistent": None})
                continue
            in_range = [s for s in _timeline_of(person) if rng and rng[0] <= s["tick"] <= rng[1]]
            has_state = bool(in_range)
            at_or_before = [s for s in in_range if s["tick"] <= at]
            locs = sorted({s["location_id"] for s in at_or_before
                           if isinstance(s.get("location_id"), str)})
            consistent = None if not locs else all(
                loc == scene.get("primary_location_id") for loc in locs)
            part_rows.append({"entity_id": pid, "has_state": has_state,
                              "locations": locs, "consistent": consistent})
        scene_rows.append({"scene_id": sid, "tick_range": list(rng) if rng else None,
                           "primary_location_id": scene.get("primary_location_id"),
                           "participants": part_rows})
    return {"tick": at, "min_tick": lo_tick, "max_tick": max_tick, "scene_id": scene_at,
            "entities": rows, "scenes": scene_rows}


def cmd_eval(path: str, tick: int | None, as_json: bool, out: Any = None) -> int:
    out = out or sys.stdout
    try:
        result = eval_slice(load_project(path), tick)
    except NdstgError as exc:
        return _eval_error(path, as_json, out, str(exc))
    except ValueError as exc:
        return _eval_error(path, as_json, out, str(exc))
    except Exception as exc:  # last-resort guard, same contract as validate
        return _eval_error(path, as_json, out, f"internal error while evaluating: {exc!r}")
    if as_json:
        print(json.dumps({"path": str(path), "ok": True, **result}, ensure_ascii=False), file=out)
        return 0
    print(f"tick {result['tick']}/{result['max_tick']} scene={result['scene_id'] or '-'}", file=out)
    for row in result["entities"]:
        tag = f" tag={row['status_tag']}" if row["status_tag"] else ""
        note = f" [{row['lifespan_note']}]" if row.get("lifespan_note") else ""
        print(f"{row['entity_id']} {row['canonical_name'] or ''} {row['entity_type'] or ''} "
              f"state@{row['state_tick'] if row['state_tick'] is not None else '-'} "
              f"loc={row['location_id'] or '-'} {row['status']}{tag}{note}", file=out)
    for scene in result["scenes"]:
        def _part_label(p: dict[str, Any]) -> str:
            verdict = "ok" if p["consistent"] is True else ("mismatch" if p["consistent"] is False else "n/a")
            return f"{p['entity_id']}({','.join(p['locations']) or 'no-state'},has_state={p['has_state']},{verdict})"
        parts = " ".join(_part_label(p) for p in scene["participants"])
        print(f"scene {scene['scene_id']} primary={scene['primary_location_id']} {parts}".rstrip(), file=out)
    return 0


def _eval_error(path: str, as_json: bool, out: Any, message: str) -> int:
    if as_json:
        print(json.dumps({"path": str(path), "ok": False, "error": message}, ensure_ascii=False), file=out)
    else:
        print(f"eval: {message}", file=out)
    return 1


# ---------------------------------------------------------------------------
# audit
# ---------------------------------------------------------------------------

def _is_cjk(text: str) -> bool:
    return bool(text) and all("一" <= ch <= "鿿" for ch in text)


def _known_names(project: dict[str, Any]) -> set[str]:
    known: set[str] = set()
    for entity in _raw_rows(project, "entities"):
        if not isinstance(entity, dict):
            continue
        aliases = entity.get("aliases")
        names = [entity.get("canonical_name")] + (list(aliases) if isinstance(aliases, list) else [])
        for name in names:
            if isinstance(name, str) and name:
                known.add(name)
                base = re.split(r"[（(]", name)[0].strip()
                if len(base) >= 2:
                    known.add(base)
    return known


def parse_chapters_spec(spec: str) -> tuple[Path, int, int]:
    """`DIR[:START[-END]]` -> (directory, lo, hi). A bare DIR reads every
    chapterN file present. Empty dir, chapter 0, and reversed ranges are
    usage errors (ValueError -> exit 2)."""
    match = re.search(r":(\d+)(?:-(\d+))?$", spec)
    if match:
        lo = int(match.group(1))
        hi = int(match.group(2)) if match.group(2) else lo
        dir_text = spec[:match.start()]
        if not dir_text.strip():
            raise ValueError(f"empty chapter directory in {spec!r}")
        directory = Path(dir_text)
    else:
        if not spec.strip():
            raise ValueError("empty chapter directory")
        directory, lo, hi = Path(spec), 1, None
    if lo < 1 or (hi is not None and hi < 1):
        raise ValueError(f"chapter numbers start at 1 in {spec!r}")
    if hi is None:
        found = [int(m.group(1)) for f in directory.glob("chapter*_content.txt")
                 if (m := re.match(r"chapter(\d+)_content\.txt$", f.name))]
        lo, hi = (min(found), max(found)) if found else (1, 0)
    if hi < lo:
        raise ValueError(f"bad chapter range in {spec!r}")
    return directory, lo, hi


def _read_chapters(directory: Path, lo: int, hi: int) -> tuple[dict[int, list[str]], dict[str, Any]]:
    """Strict UTF-8 chapter reads, bounded by files actually present:
    iterate present ∩ [lo, hi] only, count missing arithmetically, and
    enumerate missing numbers by walking gaps between consecutive present
    chapters (capped) — a 1-10**8 range finishes immediately. Per-file
    failures (decode error, vanished between stat and read) land in
    `errors`, never silently counted read."""
    texts: dict[int, list[str]] = {}
    errors: list[dict[str, Any]] = []
    enumerated: list[int] = []
    missing_count = 0
    if hi >= lo:
        present: set[int] = set()
        for f in directory.glob("chapter*_content.txt") if directory.is_dir() else []:
            m = re.match(r"chapter(\d+)_content\.txt$", f.name)
            if m:
                present.add(int(m.group(1)))
        in_range = sorted(n for n in present if lo <= n <= hi)
        for num in in_range:
            f = directory / f"chapter{num}_content.txt"
            try:
                texts[num] = f.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError as exc:
                errors.append({"chapter": num, "error": f"not valid UTF-8 ({exc})"})
            except OSError as exc:
                errors.append({"chapter": num, "error": str(exc)})
        error_chapters = {e["chapter"] for e in errors}
        missing_count = (hi - lo + 1) - len(texts) - len(error_chapters)
        # Enumerate by gaps: [lo, first) then between consecutive present
        # numbers, then (last, hi] — stopping at the cap, O(present + cap).
        cursor = lo
        for num in in_range + [hi + 1]:
            gap_start = cursor
            gap_end = num - 1
            for candidate in range(gap_start, gap_end + 1):
                if candidate in error_chapters:
                    continue
                enumerated.append(candidate)
                if len(enumerated) >= AUDIT_RANGE_ENUM_CAP:
                    break
            if len(enumerated) >= AUDIT_RANGE_ENUM_CAP:
                break
            cursor = num + 1
    info: dict[str, Any] = {"errors": errors, "missing_count": max(missing_count, 0),
                            "missing_chapters": enumerated}
    return texts, info


def audit_candidates(project: dict[str, Any], directory: Path, lo: int, hi: int,
                     props: tuple[str, ...] = DEFAULT_PROPS) -> dict[str, Any]:
    """Read-only chapter scan. Caller guarantees the project loaded: known
    names come from real data, never from an empty stand-in."""
    known = _known_names(project)
    texts, chapter_info = _read_chapters(directory, lo, hi)
    full = "\n".join(line for lines in texts.values() for line in lines)

    counts: dict[str, int] = {}
    for i, ch in enumerate(full):
        if ch not in SURNAMES:
            continue
        for size in (2, 3):
            name = full[i:i + size]
            if len(name) == size and _is_cjk(name) and name[-1] not in "的了是也":
                counts[name] = counts.get(name, 0) + 1
    for kin in KINSHIP:
        if full.count(kin) >= MIN_PERSON_HITS:
            counts[kin] = max(counts.get(kin, 0), full.count(kin))
    candidates = []
    suppressed: list[dict[str, Any]] = []
    for name, n in counts.items():
        if n < MIN_PERSON_HITS or name in known:
            continue
        # A 2-char fragment of a known name （黄警 of 黄警官） is the same person,
        # not a candidate. Longer candidates are NEVER suppressed by mere
        # containment — a real 3-char person （王小明） must not vanish because a
        # known name happens to contain a syllable. Suppressed fragments are
        # still reported (debug) so the noise floor stays inspectable.
        if len(name) == 2 and any(name in k or k in name for k in known if len(k) >= 2):
            suppressed.append({"name": name, "count": n, "reason": "fragment-of-known-name"})
            continue
        # Extended fragments （高阳说/高阳跟） start with a full known name:
        # suppress as debug-logged noise, never as silent deletion.
        if len(name) >= 3 and any(name.startswith(k) for k in known if len(k) >= 2):
            suppressed.append({"name": name, "count": n, "reason": "known-prefix-fragment"})
            continue
        candidates.append({"name": name, "count": n})
    candidates.sort(key=lambda c: (-c["count"], c["name"]))

    prop_hits: dict[str, Any] = {}
    for word in props:
        if not word or full.count(word) == 0:
            continue
        hits = []
        for num, lines in texts.items():
            for idx, line in enumerate(lines, 1):
                if word in line and len(hits) < 3:
                    hits.append({"chapter": num, "line": idx, "text": line.strip()[:80]})
            if len(hits) >= 3:
                break
        prop_hits[word] = {"count": full.count(word), "hits": hits}

    def _scan(patterns: tuple[str, ...], cap: int = 120) -> list[dict[str, Any]]:
        rows = []
        for num, lines in texts.items():
            for idx, line in enumerate(lines, 1):
                if any(p in line for p in patterns):
                    rows.append({"chapter": num, "line": idx, "text": line.strip()[:80]})
                    if len(rows) >= cap:
                        return rows
        return rows

    return {"chapters": [lo, hi], "files_read": sorted(texts),
            "missing_chapters": chapter_info["missing_chapters"],
            "missing_count": chapter_info["missing_count"],
            "chapter_errors": chapter_info["errors"],
            "person_candidates": candidates[:PERSON_CANDIDATE_CAP],
            "person_candidates_total": len(candidates),
            "person_candidates_suppressed": suppressed,
            "prop_hits": prop_hits,
            "rule_lines": _scan(RULE_PATTERNS), "event_lines": _scan(EVENT_WORDS)}


def cmd_audit(path: str, chapters_spec: str, props_arg: str | None, as_json: bool,
              out: Any = None) -> int:
    """Audit semantics (documented choice): candidates never fail the run
    (exit 0), but a project that failed to load, a nonexistent chapter
    directory, or zero files read over a non-empty explicit range are
    failures to audit at all -> ok:false, exit 1. Usage errors (bad range
    syntax) stay exit 2. Partial missing chapters stay a warning field."""
    out = out or sys.stdout
    try:
        directory, lo, hi = parse_chapters_spec(chapters_spec)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    props = tuple(p.strip() for p in props_arg.split(",")) if props_arg else DEFAULT_PROPS
    try:
        project = load_project(path)
    except NdstgError as exc:
        if as_json:
            print(json.dumps({"path": str(path), "ok": False, "error": str(exc)}, ensure_ascii=False), file=out)
        else:
            print(f"audit: project failed to load: {exc}", file=out)
        return 1
    except Exception as exc:
        if as_json:
            print(json.dumps({"path": str(path), "ok": False,
                              "error": f"internal error: {exc!r}"}, ensure_ascii=False), file=out)
        else:
            print(f"audit: internal error: {exc!r}", file=out)
        return 1
    if not directory.is_dir():
        msg = f"chapter directory does not exist: {directory}"
        if as_json:
            print(json.dumps({"path": str(path), "ok": False, "error": msg}, ensure_ascii=False), file=out)
        else:
            print(f"audit: {msg}", file=out)
        return 1
    try:
        result = audit_candidates(project, directory, lo, hi, props)
    except Exception as exc:
        if as_json:
            print(json.dumps({"path": str(path), "ok": False,
                              "error": f"internal error: {exc!r}"}, ensure_ascii=False), file=out)
        else:
            print(f"audit: internal error: {exc!r}", file=out)
        return 1
    # Explicit non-empty range with nothing read is an audit failure, not a
    # successful empty scan (a bare dir with no chapter files is lo>hi).
    explicit = bool(re.search(r":\d", chapters_spec))
    nothing_read = not result["files_read"]
    if explicit and hi >= lo and nothing_read:
        msg = (f"no chapter files could be read in {directory} for chapters {lo}-{hi} "
               f"(missing={result['missing_count']}, errors={len(result['chapter_errors'])})")
        if as_json:
            print(json.dumps({"path": str(path), "ok": False, "error": msg, **result},
                             ensure_ascii=False), file=out)
        else:
            print(f"audit: {msg}", file=out)
        return 1
    if as_json:
        print(json.dumps({"path": str(path), "ok": True, **result}, ensure_ascii=False), file=out)
        return 0
    print(f"chapters {lo}-{hi} files={len(result['files_read'])} "
          f"missing_count={result['missing_count']} missing={result['missing_chapters']}", file=out)
    if result["chapter_errors"]:
        print("chapter read errors:", file=out)
        for err in result["chapter_errors"]:
            print(f"  ch{err['chapter']}: {err['error']}", file=out)
    print("person candidates (unnamed in data, >=%d hits, total %d, showing %d):" % (
        MIN_PERSON_HITS, result["person_candidates_total"], len(result["person_candidates"])), file=out)
    for cand in result["person_candidates"]:
        print(f"  {cand['name']} x{cand['count']}", file=out)
    print("prop hits:", file=out)
    for word, hit in result["prop_hits"].items():
        first = hit["hits"][0] if hit["hits"] else None
        where = f" first ch{first['chapter']}:{first['line']}" if first else ""
        print(f"  {word} x{hit['count']}{where}", file=out)
    for label, key in (("rule lines:", "rule_lines"), ("event lines:", "event_lines")):
        print(label, file=out)
        for row in result[key]:
            print(f"  ch{row['chapter']}:{row['line']} {row['text']}", file=out)
    return 0


def run(action: str | None, args: Any) -> int:
    """Dispatch one `ndstg` subcommand. `args` is the cli.py namespace."""
    if action == "validate":
        return cmd_validate(args.path, bool(getattr(args, "json", False)))
    if action == "eval":
        return cmd_eval(args.path, getattr(args, "tick", None), bool(getattr(args, "json", False)))
    if action == "audit":
        return cmd_audit(args.path, args.chapters, getattr(args, "props", None),
                         bool(getattr(args, "json", False)))
    print("usage: freehand ndstg {validate,eval,audit} ...", file=sys.stderr)
    return 2
