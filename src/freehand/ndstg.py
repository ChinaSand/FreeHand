"""NDSTG graph-data tooling behind `freehand ndstg` (validate / eval / audit).

Stdlib only. This module never becomes a model tool: the model reaches it from
bash as `freehand ndstg ...`, the same way it reaches MCP servers. It loads
either the shipped single-file demo (`window.freehandNdstgDemo = {...}` in a
.js file, long strings joined with JS `+`) or a project directory
(manifest.json plus recursively merged shard *.json files) into one Project
dict, then checks invariants, slices state at a tick, or lists chapter-text
candidates the data does not yet name. Audit is read-only: candidates are
prompts for a person, never errors and never automatic edits.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ENTITY_TYPES = ("character", "location", "item", "faction_or_rule")
DIRECTIONS = ("directed", "undirected")
LIST_KEYS = ("ticks", "scenes", "chapters", "entities", "edges")

# Check ids in report order. PASS lines are emitted for checks with no issues,
# so a clean run still shows what was verified.
CHECKS = (
    "NDSTG_TICK_SEQUENCE", "NDSTG_DUP_ID", "NDSTG_ENTITY_TYPE", "NDSTG_LIFESPAN",
    "NDSTG_STATE_TICK", "NDSTG_TICK_ENTITY", "NDSTG_TICK_EDGE",
    "NDSTG_SCENE_PARTITION", "NDSTG_CHAPTER_UNION", "NDSTG_SOURCE_CHAPTERS",
    "NDSTG_PRIMARY_LOCATION", "NDSTG_STATE_LOCATION", "NDSTG_STATE_SCENE",
    "NDSTG_PARTICIPANT_REF", "NDSTG_PARTICIPANT_STATE", "NDSTG_SPATIAL_ENDPOINTS",
    "NDSTG_DIRECTION", "NDSTG_VIZ", "NDSTG_LOCATION_DRIFT",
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


class NdstgError(Exception):
    """A project path that cannot be loaded at all (missing, unparseable)."""


def _empty_project() -> dict[str, Any]:
    return {"schema": None, "project": {}, "ticks": [], "scenes": [],
            "chapters": [], "entities": [], "edges": []}


def _classify_list(items: list) -> str | None:
    if not items or not all(isinstance(x, dict) for x in items):
        return None
    first = items[0]
    if "entity_id" in first:
        return "entities"
    if "edge_id" in first:
        return "edges"
    if "scene_id" in first and "tick_range" in first:
        return "scenes"
    if "chapter_id" in first:
        return "chapters"
    if "tick" in first and "scene_id" in first:
        return "ticks"
    return None


def _merge(acc: dict[str, Any], obj: Any) -> None:
    """Fold one parsed JSON value into the accumulator (lists extend, meta fills once)."""
    if isinstance(obj, dict):
        for key in LIST_KEYS:
            if isinstance(obj.get(key), list):
                acc[key].extend(obj[key])
        meta = obj.get("project_meta") or obj.get("project")
        if isinstance(meta, dict) and not acc["project"]:
            acc["project"] = meta
        if isinstance(obj.get("schema"), str) and not acc["schema"]:
            acc["schema"] = obj["schema"]
    elif isinstance(obj, list):
        key = _classify_list(obj)
        if key:
            acc[key].extend(obj)


def _read_json(path: Path) -> Any:
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        raise NdstgError(f"{path}: {exc}") from exc
    try:
        return json.loads(text)
    except ValueError as exc:
        raise NdstgError(f"{path}: invalid JSON ({exc})") from exc


def _js_payload(text: str) -> Any:
    """Parse the object literal of a `window.NAME = {...}` assignment (brace-balanced,
    JS string concatenation collapsed, as in the shipped demo file)."""
    match = re.search(r"window\.[\w$]+\s*=", text)
    start = text.find("{", match.end()) if match else -1
    if start < 0:
        raise NdstgError("no window assignment with an object literal found")
    depth, in_str, esc, end = 0, False, False, -1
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
                end = i + 1
                break
    if end < 0:
        raise NdstgError("unterminated object literal in window assignment")
    raw = re.sub(r'"\s*\+\s*"', "", text[start:end])
    try:
        return json.loads(raw)
    except ValueError as exc:
        raise NdstgError(f"window assignment is not valid JSON ({exc})") from exc


def load_project(path: str | Path) -> dict[str, Any]:
    """Load a .js demo file, a .json file, or a project directory into one dict.

    Directory form: manifest.json (if present) contributes project_meta and any
    embedded lists, then every *.json below the directory is merged once.
    Raises NdstgError only when nothing can be read or parsed at all."""
    root = Path(path)
    if not root.exists():
        raise NdstgError(f"no such path: {root}")
    acc = _empty_project()
    if root.is_file():
        try:
            text = root.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            raise NdstgError(f"{root}: {exc}") from exc
        if root.suffix == ".js":
            _merge(acc, _js_payload(text))
        else:
            try:
                _merge(acc, json.loads(text))
            except ValueError as exc:
                raise NdstgError(f"{root}: invalid JSON ({exc})") from exc
        return acc
    seen: set[Path] = set()
    manifest = root / "manifest.json"
    if manifest.is_file():
        seen.add(manifest.resolve())
        _merge(acc, _read_json(manifest))
    for shard in sorted(root.rglob("*.json")):
        if shard.resolve() in seen:
            continue
        seen.add(shard.resolve())
        _merge(acc, _read_json(shard))
    if not any(acc[k] for k in LIST_KEYS) and not manifest.is_file():
        raise NdstgError(f"{root}: no manifest.json and no *.json project shards found")
    return acc


def _rows(project: dict[str, Any], key: str) -> list[Any]:
    value = project.get(key)
    return value if isinstance(value, list) else []


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _range(value: Any) -> tuple[int, int] | None:
    if isinstance(value, (list, tuple)) and len(value) == 2 and _is_int(value[0]) and _is_int(value[1]):
        return value[0], value[1]
    return None


def _str_id(row: Any, key: str) -> str | None:
    if isinstance(row, dict) and isinstance(row.get(key), str) and row[key]:
        return row[key]
    return None


def _chapter_number(chapter: Any) -> int | None:
    if not isinstance(chapter, dict):
        return None
    if _is_int(chapter.get("source_chapter")):
        return chapter["source_chapter"]
    match = re.search(r"(\d+)", str(chapter.get("chapter_id") or ""))
    return int(match.group(1)) if match else None


class _Issues:
    def __init__(self) -> None:
        self.items: list[dict[str, Any]] = []

    def add(self, check: str, level: str, message: str, **loc: Any) -> None:
        issue = {"check": check, "level": level, "message": message}
        issue.update({k: v for k, v in loc.items() if v is not None})
        self.items.append(issue)

    def counts(self) -> dict[str, int]:
        out = {"PASS": 0, "WARN": 0, "FAIL": 0}
        failed = {i["check"] for i in self.items if i["level"] == "FAIL"}
        warned = {i["check"] for i in self.items if i["level"] == "WARN"} - failed
        for check in CHECKS:
            if check in failed:
                continue
            out["WARN" if check in warned else "PASS"] += 1
        out["FAIL"] = sum(1 for i in self.items if i["level"] == "FAIL")
        out["WARN"] = sum(1 for i in self.items if i["level"] == "WARN")
        return out


def validate_project(project: dict[str, Any]) -> list[dict[str, Any]]:
    """Every structural invariant, as issue dicts. Never raises on bad shapes:
    malformed rows become FAIL issues with locators instead of tracebacks."""
    iss = _Issues()
    ticks = [t for t in _rows(project, "ticks") if isinstance(t, dict)]
    scenes = [s for s in _rows(project, "scenes") if isinstance(s, dict)]
    chapters = [c for c in _rows(project, "chapters") if isinstance(c, dict)]
    entities = [e for e in _rows(project, "entities") if isinstance(e, dict)]
    edges = [e for e in _rows(project, "edges") if isinstance(e, dict)]

    # Tick sequence: present, integral, continuous, no duplicates.
    tick_vals = [t.get("tick") for t in ticks]
    int_ticks = [v for v in tick_vals if _is_int(v)]
    if not ticks:
        iss.add("NDSTG_TICK_SEQUENCE", "FAIL", "no tick records")
    for row, val in zip(ticks, tick_vals):
        if not _is_int(val):
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL", f"tick record without an integer tick: {row.get('tick')!r}")
    if int_ticks:
        for missing in sorted(set(range(min(int_ticks), max(int_ticks) + 1)) - set(int_ticks)):
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL", f"missing tick {missing}", tick=missing)
        for dup in sorted({v for v in int_ticks if int_ticks.count(v) > 1}):
            iss.add("NDSTG_TICK_SEQUENCE", "FAIL", f"duplicate tick {dup}", tick=dup)
    tick_set = set(int_ticks)

    # Duplicate ids in every collection.
    for rows, key, label in ((entities, "entity_id", "entity"), (edges, "edge_id", "edge"),
                             (scenes, "scene_id", "scene"), (chapters, "chapter_id", "chapter")):
        seen: dict[str, int] = {}
        for row in rows:
            rid = _str_id(row, key)
            if rid is None:
                iss.add("NDSTG_DUP_ID", "FAIL", f"{label} row without a {key}")
            else:
                seen[rid] = seen.get(rid, 0) + 1
        for rid, n in sorted(seen.items()):
            if n > 1:
                iss.add("NDSTG_DUP_ID", "FAIL", f"duplicate {label} id {rid} ({n} rows)", **{f"{label}_id": rid})

    entity_by_id = {eid: e for e in entities if (eid := _str_id(e, "entity_id"))}
    edge_by_id = {eid: e for e in edges if (eid := _str_id(e, "edge_id"))}
    scene_by_id = {sid: s for s in scenes if (sid := _str_id(s, "scene_id"))}

    for entity in entities:
        eid = _str_id(entity, "entity_id") or "?"
        if entity.get("entity_type") not in ENTITY_TYPES:
            iss.add("NDSTG_ENTITY_TYPE", "FAIL",
                    f"entity_type {entity.get('entity_type')!r} not in {ENTITY_TYPES}", entity_id=eid)
        timeline = entity.get("state_timeline") if isinstance(entity.get("state_timeline"), list) else []
        state_ticks = [s.get("tick") for s in timeline if isinstance(s, dict)]
        life = _range(entity.get("lifespan_ticks"))
        if not timeline:
            iss.add("NDSTG_LIFESPAN", "FAIL", "entity has no state_timeline points", entity_id=eid)
        elif not all(_is_int(v) for v in state_ticks):
            iss.add("NDSTG_LIFESPAN", "FAIL", "state point without an integer tick", entity_id=eid)
        elif state_ticks != sorted(set(state_ticks)):
            iss.add("NDSTG_LIFESPAN", "FAIL",
                    f"state ticks not strictly increasing: {state_ticks}", entity_id=eid)
        if life is None:
            iss.add("NDSTG_LIFESPAN", "FAIL",
                    f"lifespan_ticks {entity.get('lifespan_ticks')!r} is not an [int, int] range", entity_id=eid)
        elif state_ticks and all(_is_int(v) for v in state_ticks):
            if life[0] != min(state_ticks) or life[1] != max(state_ticks):
                iss.add("NDSTG_LIFESPAN", "FAIL",
                        f"lifespan {list(life)} != state extremes [{min(state_ticks)}, {max(state_ticks)}]",
                        entity_id=eid)
        if not isinstance(entity.get("viz_base"), dict):
            iss.add("NDSTG_VIZ", "WARN", "entity has no viz_base", entity_id=eid)

    # State points must land on a tick record and inside their scene's range,
    # at a location entity, in a known scene.
    for entity in entities:
        eid = _str_id(entity, "entity_id") or "?"
        timeline = entity.get("state_timeline") if isinstance(entity.get("state_timeline"), list) else []
        for state in timeline:
            if not isinstance(state, dict):
                continue
            tick = state.get("tick")
            loc = {"entity_id": eid, "tick": tick if _is_int(tick) else None,
                   "scene_id": _str_id(state, "scene_id") or state.get("scene_id")}
            if _is_int(tick) and tick_set and tick not in tick_set:
                iss.add("NDSTG_STATE_TICK", "FAIL", "state tick has no ticks[] record", **loc)
            scene = scene_by_id.get(state.get("scene_id") or "")
            rng = _range(scene.get("tick_range")) if scene else None
            if scene is None:
                iss.add("NDSTG_STATE_SCENE", "FAIL",
                        f"state scene_id {state.get('scene_id')!r} is not a known scene", **loc)
            elif rng is not None and _is_int(tick) and not rng[0] <= tick <= rng[1]:
                iss.add("NDSTG_STATE_SCENE", "FAIL",
                        f"state tick {tick} outside scene range {list(rng)}", **loc)
            if state.get("location_id") is not None:
                loc_ent = entity_by_id.get(state["location_id"]) if isinstance(state["location_id"], str) else None
                if loc_ent is None or loc_ent.get("entity_type") != "location":
                    iss.add("NDSTG_STATE_LOCATION", "FAIL",
                            f"location_id {state.get('location_id')!r} is not a location entity", **loc)
            viz = state.get("viz_state")
            if not isinstance(viz, dict):
                iss.add("NDSTG_VIZ", "WARN", "state point has no viz_state", **loc)
            elif "color" not in viz and "status_tag" not in viz:
                iss.add("NDSTG_VIZ", "WARN", "viz_state has neither color nor status_tag", **loc)
            # Location drift: a candidate, hence WARN. Scenes declared non-unified
            # in space may legitimately span places, so they are exempt.
            if (scene is not None and state.get("location_id")
                    and scene.get("spatially_unified") is not False
                    and state["location_id"] != scene.get("primary_location_id")):
                iss.add("NDSTG_LOCATION_DRIFT", "WARN",
                        f"state location {state['location_id']} != scene primary "
                        f"{scene.get('primary_location_id')}", **loc)

    # Tick <-> state bidirection, entities and edges.
    claimed_e = {(t.get("tick"), eid) for t in ticks if _is_int(t.get("tick"))
                 for eid in (t.get("changed_entities") or []) if isinstance(eid, str)}
    actual_e = {(s.get("tick"), eid) for eid, e in entity_by_id.items()
                for s in (e.get("state_timeline") or []) if isinstance(s, dict) and _is_int(s.get("tick"))}
    for tick, eid in sorted(claimed_e - actual_e, key=lambda p: (p[0], p[1])):
        iss.add("NDSTG_TICK_ENTITY", "FAIL", "tick claims changed entity with no state point",
                tick=tick, entity_id=eid)
    for tick, eid in sorted(actual_e - claimed_e, key=lambda p: (p[0], p[1])):
        iss.add("NDSTG_TICK_ENTITY", "FAIL", "state point not claimed by its tick changed_entities",
                tick=tick, entity_id=eid)
    claimed_g = {(t.get("tick"), gid) for t in ticks if _is_int(t.get("tick"))
                 for gid in (t.get("changed_edges") or []) if isinstance(gid, str)}
    actual_g = {(s.get("tick"), gid) for gid, e in edge_by_id.items()
                for s in (e.get("state_timeline") or []) if isinstance(s, dict) and _is_int(s.get("tick"))}
    for tick, gid in sorted(claimed_g - actual_g, key=lambda p: (p[0], p[1])):
        iss.add("NDSTG_TICK_EDGE", "FAIL", "tick claims changed edge with no state point",
                tick=tick, edge_id=gid)
    for tick, gid in sorted(actual_g - claimed_g, key=lambda p: (p[0], p[1])):
        iss.add("NDSTG_TICK_EDGE", "FAIL", "edge state point not claimed by its tick changed_edges",
                tick=tick, edge_id=gid)

    # Scenes partition the tick span without gaps or overlaps, and own their ticks.
    if int_ticks:
        expected = min(int_ticks)
        ordered = sorted((s for s in scenes if _range(s.get("tick_range"))),
                         key=lambda s: (_range(s.get("tick_range"))[0], _str_id(s, "scene_id") or ""))
        for scene in scenes:
            if _range(scene.get("tick_range")) is None:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"tick_range {scene.get('tick_range')!r} is not an [int, int] range",
                        scene_id=_str_id(scene, "scene_id"))
        for scene in ordered:
            sid = _str_id(scene, "scene_id") or "?"
            lo, hi = _range(scene.get("tick_range"))
            if hi < lo:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL", f"tick_range {list((lo, hi))} is inverted", scene_id=sid)
            elif lo != expected:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"scene starts at {lo}, expected {expected} (gap or overlap)", scene_id=sid)
            expected = max(expected, hi + 1)
        if ordered and expected != max(int_ticks) + 1:
            iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                    f"scenes end at {expected - 1}, ticks end at {max(int_ticks)}")
        for tick_row in ticks:
            scene = scene_by_id.get(tick_row.get("scene_id") or "")
            rng = _range(scene.get("tick_range")) if scene else None
            if scene is not None and rng is not None and _is_int(tick_row.get("tick")) \
                    and not rng[0] <= tick_row["tick"] <= rng[1]:
                iss.add("NDSTG_SCENE_PARTITION", "FAIL",
                        f"tick {tick_row['tick']} assigned to scene {scene.get('scene_id')} "
                        f"outside its range {list(rng)}",
                        tick=tick_row["tick"], scene_id=scene.get("scene_id"))

    # Chapters are exactly the union of their member scenes; scene provenance
    # numbers must all resolve to a chapter object.
    chapter_nums = {n for n in (_chapter_number(c) for c in chapters) if n is not None}
    for chapter in chapters:
        cid = _str_id(chapter, "chapter_id") or "?"
        member_ids = chapter.get("scene_ids") if isinstance(chapter.get("scene_ids"), list) else []
        ranges = []
        for sid in member_ids:
            member = scene_by_id.get(sid) if isinstance(sid, str) else None
            if member is None:
                iss.add("NDSTG_CHAPTER_UNION", "FAIL", f"chapter lists unknown scene {sid!r}", chapter_id=cid)
            elif _range(member.get("tick_range")):
                ranges.append(_range(member.get("tick_range")))
        crng = _range(chapter.get("tick_range"))
        if not member_ids:
            iss.add("NDSTG_CHAPTER_UNION", "FAIL", "chapter has no member scenes", chapter_id=cid)
        elif crng is None:
            iss.add("NDSTG_CHAPTER_UNION", "FAIL",
                    f"tick_range {chapter.get('tick_range')!r} is not an [int, int] range", chapter_id=cid)
        elif ranges and crng != (min(r[0] for r in ranges), max(r[1] for r in ranges)):
            iss.add("NDSTG_CHAPTER_UNION", "FAIL",
                    f"chapter range {list(crng)} != member scene union "
                    f"{[min(r[0] for r in ranges), max(r[1] for r in ranges)]}", chapter_id=cid)
    for scene in scenes:
        sid = _str_id(scene, "scene_id") or "?"
        srcs = scene.get("source_chapters")
        if srcs is None:
            continue
        if not isinstance(srcs, list):
            iss.add("NDSTG_SOURCE_CHAPTERS", "FAIL", f"source_chapters {srcs!r} is not a list", scene_id=sid)
            continue
        for num in srcs:
            if not _is_int(num) or num <= 0 or num not in chapter_nums:
                iss.add("NDSTG_SOURCE_CHAPTERS", "FAIL",
                        f"source_chapters entry {num!r} has no chapter object", scene_id=sid)

    # Scene primary location and participants.
    for scene in scenes:
        sid = _str_id(scene, "scene_id") or "?"
        rng = _range(scene.get("tick_range"))
        primary = entity_by_id.get(scene.get("primary_location_id") or "")
        if primary is None or primary.get("entity_type") != "location":
            iss.add("NDSTG_PRIMARY_LOCATION", "FAIL",
                    f"primary_location_id {scene.get('primary_location_id')!r} is not a location entity",
                    scene_id=sid)
        participants = scene.get("participant_ids") if isinstance(scene.get("participant_ids"), list) else []
        for pid in participants:
            person = entity_by_id.get(pid) if isinstance(pid, str) else None
            if person is None:
                iss.add("NDSTG_PARTICIPANT_REF", "FAIL", f"participant {pid!r} is not a known entity",
                        scene_id=sid, entity_id=pid if isinstance(pid, str) else None)
            elif rng is not None:
                timeline = person.get("state_timeline") or []
                if not any(isinstance(s, dict) and _is_int(s.get("tick")) and rng[0] <= s["tick"] <= rng[1]
                           for s in timeline):
                    iss.add("NDSTG_PARTICIPANT_STATE", "WARN",
                            "participant has no state point inside the scene range",
                            scene_id=sid, entity_id=pid)

    # Edges: spatial topology joins two places; direction is an enum.
    for edge in edges:
        gid = _str_id(edge, "edge_id") or "?"
        if edge.get("edge_category") == "spatial_topology":
            for end in ("source_id", "target_id"):
                node = entity_by_id.get(edge.get(end) or "")
                if node is None or node.get("entity_type") != "location":
                    iss.add("NDSTG_SPATIAL_ENDPOINTS", "FAIL",
                            f"spatial_topology {end} {edge.get(end)!r} is not a location entity",
                            edge_id=gid, entity_id=edge.get(end) if isinstance(edge.get(end), str) else None)
        if not isinstance(edge.get("viz_edge"), dict):
            iss.add("NDSTG_VIZ", "WARN", "edge has no viz_edge", edge_id=gid)
        directions = []
        if edge.get("direction") is not None:
            directions.append((None, edge.get("direction")))
        for state in (edge.get("state_timeline") or []):
            if isinstance(state, dict) and state.get("direction") is not None:
                directions.append((state.get("tick") if _is_int(state.get("tick")) else None, state["direction"]))
        for tick, value in directions:
            if value not in DIRECTIONS:
                iss.add("NDSTG_DIRECTION", "FAIL",
                        f"direction {value!r} not in {DIRECTIONS}", edge_id=gid, tick=tick)
    return iss.items


def _issue_line(issue: dict[str, Any]) -> str:
    loc = " ".join(f"{k}={issue[k]}" for k in ("entity_id", "edge_id", "scene_id", "chapter_id", "tick")
                   if issue.get(k) is not None)
    head = f"{issue['level']} [{issue['check']}]"
    return f"{head} {loc}: {issue['message']}" if loc else f"{head} {issue['message']}"


def cmd_validate(path: str, as_json: bool, out: Any = None) -> int:
    out = out or sys.stdout
    try:
        project = load_project(path)
        issues = validate_project(project)
    except NdstgError as exc:
        issues = [{"check": "NDSTG_LOAD", "level": "FAIL", "message": str(exc)}]
    counts = _Issues()
    counts.items = issues
    summary = counts.counts()
    load_failed = any(i["check"] == "NDSTG_LOAD" for i in issues)
    if load_failed:  # nothing was checked; claiming PASSes would mislead hooks
        summary["PASS"] = 0
    if as_json:
        by_check: dict[str, list] = {}
        for issue in issues:
            by_check.setdefault(issue["check"], []).append(issue)
        passed = [] if load_failed else [c for c in CHECKS if c not in by_check]
        payload = {"path": str(path), "ok": summary["FAIL"] == 0, "counts": summary,
                   "passed_checks": passed,
                   "issues": issues}
        print(json.dumps(payload, ensure_ascii=False), file=out)
    else:
        shown = set()
        if load_failed:
            for issue in issues:
                print(_issue_line(issue), file=out)
        else:
            for check in CHECKS:
                group = [i for i in issues if i["check"] == check]
                if not group:
                    print(f"PASS [{check}]", file=out)
                else:
                    shown.add(check)
                    for issue in group:
                        print(_issue_line(issue), file=out)
            for issue in issues:
                if issue["check"] not in shown:
                    print(_issue_line(issue), file=out)
        print(f"{path}: {summary['PASS']} PASS, {summary['WARN']} WARN, {summary['FAIL']} FAIL", file=out)
    return 1 if summary["FAIL"] else 0


def eval_slice(project: dict[str, Any], tick: int | None = None) -> dict[str, Any]:
    """State carry-forward slice at one tick: current point, place, faded flag per entity."""
    entities = [e for e in _rows(project, "entities") if isinstance(e, dict)]
    scenes = [s for s in _rows(project, "scenes") if isinstance(s, dict)]
    int_ticks = [t["tick"] for t in _rows(project, "ticks")
                 if isinstance(t, dict) and _is_int(t.get("tick"))]
    max_tick = max(int_ticks) if int_ticks else 0
    at = max_tick if tick is None else tick
    rows = []
    for entity in entities:
        eid = _str_id(entity, "entity_id") or "?"
        timeline = sorted((s for s in (entity.get("state_timeline") or [])
                           if isinstance(s, dict) and _is_int(s.get("tick"))),
                          key=lambda s: s["tick"])
        current = next((s for s in reversed(timeline) if s["tick"] <= at), None)
        life = _range(entity.get("lifespan_ticks"))
        faded = current is not None and life is not None and at > life[1]
        status = "faded" if faded else ("active" if current else "not-yet")
        viz = current.get("viz_state") if current and isinstance(current.get("viz_state"), dict) else {}
        rows.append({"entity_id": eid, "canonical_name": entity.get("canonical_name"),
                     "entity_type": entity.get("entity_type"),
                     "state_tick": current.get("tick") if current else None,
                     "scene_id": current.get("scene_id") if current else None,
                     "location_id": current.get("location_id") if current else None,
                     "status_tag": viz.get("status_tag"), "status": status, "faded": faded})
    rows.sort(key=lambda r: r["entity_id"])

    def _scene_sort(scene: dict[str, Any]) -> tuple[int, str]:
        rng = _range(scene.get("tick_range"))
        return (rng[0] if rng else 0, _str_id(scene, "scene_id") or "")

    scene_at = None
    scene_rows = []
    entity_by_id = {eid: e for e in entities if (eid := _str_id(e, "entity_id"))}
    for scene in sorted(scenes, key=_scene_sort):
        sid = _str_id(scene, "scene_id") or "?"
        rng = _range(scene.get("tick_range"))
        if rng and rng[0] <= at <= rng[1] and scene_at is None:
            scene_at = sid
        part_rows = []
        for pid in (scene.get("participant_ids") or []):
            if not isinstance(pid, str):
                continue
            person = entity_by_id.get(pid)
            locs = sorted({s.get("location_id") for s in (person.get("state_timeline") or [])
                           if isinstance(s, dict) and _is_int(s.get("tick")) and rng
                           and rng[0] <= s["tick"] <= rng[1] and isinstance(s.get("location_id"), str)})
            part_rows.append({"entity_id": pid, "has_state": bool(locs) or (
                person is not None and rng is not None and any(
                    isinstance(s, dict) and _is_int(s.get("tick")) and rng[0] <= s["tick"] <= rng[1]
                    for s in (person.get("state_timeline") or []))),
                "locations": locs,
                "consistent": all(loc == scene.get("primary_location_id") for loc in locs)})
        scene_rows.append({"scene_id": sid, "tick_range": list(rng) if rng else None,
                           "primary_location_id": scene.get("primary_location_id"),
                           "participants": part_rows})
    return {"tick": at, "max_tick": max_tick, "scene_id": scene_at, "entities": rows, "scenes": scene_rows}


def cmd_eval(path: str, tick: int | None, as_json: bool, out: Any = None) -> int:
    out = out or sys.stdout
    try:
        result = eval_slice(load_project(path), tick)
    except NdstgError as exc:
        issue = {"check": "NDSTG_LOAD", "level": "FAIL", "message": str(exc)}
        if as_json:
            print(json.dumps({"path": str(path), "ok": False, "issues": [issue]},
                             ensure_ascii=False), file=out)
        else:
            print(_issue_line(issue), file=out)
        return 1
    if as_json:
        print(json.dumps({"path": str(path), "ok": True, **result}, ensure_ascii=False), file=out)
        return 0
    print(f"tick {result['tick']}/{result['max_tick']} scene={result['scene_id'] or '-'}", file=out)
    for row in result["entities"]:
        tag = f" tag={row['status_tag']}" if row["status_tag"] else ""
        print(f"{row['entity_id']} {row['canonical_name'] or ''} {row['entity_type'] or ''} "
              f"state@{row['state_tick'] if row['state_tick'] is not None else '-'} "
              f"loc={row['location_id'] or '-'} {row['status']}{tag}", file=out)
    for scene in result["scenes"]:
        parts = " ".join(
            f"{p['entity_id']}({','.join(p['locations']) or 'no-state'},"
            f"{'ok' if p['consistent'] else 'mismatch'})" for p in scene["participants"])
        print(f"scene {scene['scene_id']} primary={scene['primary_location_id']} {parts}".rstrip(), file=out)
    return 0


def _is_cjk(text: str) -> bool:
    return bool(text) and all("一" <= ch <= "鿿" for ch in text)


def _known_names(project: dict[str, Any]) -> set[str]:
    known: set[str] = set()
    for entity in _rows(project, "entities"):
        if not isinstance(entity, dict):
            continue
        names = [entity.get("canonical_name")] + list(entity.get("aliases") or [])
        for name in names:
            if isinstance(name, str) and name:
                known.add(name)
                base = re.split(r"[（(]", name)[0].strip()
                if len(base) >= 2:
                    known.add(base)
    return known


def parse_chapters_spec(spec: str) -> tuple[Path, int, int]:
    """`DIR[:START[-END]]` -> (directory, lo, hi). A bare DIR reads every chapterN file."""
    match = re.search(r":(\d+)(?:-(\d+))?$", spec)
    directory, lo, hi = Path(spec[:match.start()]) if match else Path(spec), 1, None
    if match:
        lo = int(match.group(1))
        hi = int(match.group(2)) if match.group(2) else lo
    if hi is None:
        found = [int(m.group(1)) for f in directory.glob("chapter*_content.txt")
                 if (m := re.match(r"chapter(\d+)_content\.txt$", f.name))]
        lo, hi = (min(found), max(found)) if found else (1, 0)
    if hi < lo:
        raise ValueError(f"bad chapter range in {spec!r}")
    return directory, lo, hi


def audit_candidates(project: dict[str, Any], directory: Path, lo: int, hi: int,
                     props: tuple[str, ...] = DEFAULT_PROPS) -> dict[str, Any]:
    """Read-only chapter scan: unnamed-person candidates, prop hits, rule/event lines."""
    known = _known_names(project)
    texts: dict[int, list[str]] = {}
    missing = []
    for num in range(lo, hi + 1):
        f = directory / f"chapter{num}_content.txt"
        if f.is_file():
            texts[num] = f.read_text(encoding="utf-8", errors="replace").splitlines()
        else:
            missing.append(num)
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
    for name, n in counts.items():
        if n < MIN_PERSON_HITS or name in known:
            continue
        # A fragment of a known name （黄警 of 黄警官） is the same person, not a candidate.
        if any(name in k or k in name for k in known if len(k) >= 2):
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

    return {"chapters": [lo, hi], "files_read": sorted(texts), "missing_chapters": missing,
            "person_candidates": candidates[:50], "prop_hits": prop_hits,
            "rule_lines": _scan(RULE_PATTERNS), "event_lines": _scan(EVENT_WORDS)}


def cmd_audit(path: str, chapters_spec: str, props_arg: str | None, as_json: bool,
              out: Any = None) -> int:
    out = out or sys.stdout
    try:
        directory, lo, hi = parse_chapters_spec(chapters_spec)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    props = tuple(p.strip() for p in props_arg.split(",")) if props_arg else DEFAULT_PROPS
    try:
        project: dict[str, Any] = load_project(path)
        project_error = None
    except NdstgError as exc:  # audit still lists candidates against an empty name set
        project, project_error = _empty_project(), str(exc)
    result = audit_candidates(project, directory, lo, hi, props)
    if project_error:
        result["project_error"] = project_error
    if as_json:
        print(json.dumps({"path": str(path), "ok": True, **result}, ensure_ascii=False), file=out)
        return 0
    print(f"chapters {lo}-{hi} files={len(result['files_read'])} missing={result['missing_chapters']}", file=out)
    print("person candidates (unnamed in data, >=%d hits):" % MIN_PERSON_HITS, file=out)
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
    return 0  # candidates are not errors; audit never blocks a workflow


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
