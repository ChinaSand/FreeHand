"""NDSTG CLI tooling: validate / eval / audit against shipped data and fixtures.

Offline only. The shipped demo payload is read from `src/freehand/web/ndstg-data.js`
through `freehand.ndstg` itself (the loader under test); no model API is called.
New tests live here rather than in `test_ndstg_panel.py` (that file keeps the
panel's shipped-JS helper coverage); the brief allows either home.
"""
from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from freehand import ndstg
from freehand.server import __file__ as _server_file  # noqa: PLC0415  (path anchor only)

DATA_JS = Path(_server_file).parent / "web" / "ndstg-data.js"


@pytest.fixture(scope="module")
def demo() -> dict:
    return ndstg.load_project(DATA_JS)


def _issues(project: dict, check: str) -> list[dict]:
    return [i for i in ndstg.validate_project(project) if i["check"] == check]


def _minimal_project(**overrides) -> dict:
    project = {
        "schema": "ndstg/test",
        "project": {"title": "t", "source_chapters": [1, 1]},
        "ticks": [{"tick": 1, "scene_id": "SC_0001", "changed_entities": ["E1", "L1"],
                   "changed_edges": []}],
        "scenes": [{"scene_id": "SC_0001", "tick_range": [1, 1], "primary_location_id": "L1",
                    "participant_ids": ["E1"], "source_chapters": [1]}],
        "chapters": [{"chapter_id": "CH_0001", "source_chapter": 1, "tick_range": [1, 1],
                      "scene_ids": ["SC_0001"]}],
        "entities": [
            {"entity_id": "E1", "canonical_name": "甲", "entity_type": "character",
             "lifespan_ticks": [1, 1], "viz_base": {"canvas_pos": {"x": 0.1, "y": 0.1}},
             "state_timeline": [{"tick": 1, "scene_id": "SC_0001", "location_id": "L1",
                                 "viz_state": {"color": "#111111"}}]},
            {"entity_id": "L1", "canonical_name": "地", "entity_type": "location",
             "lifespan_ticks": [1, 1], "viz_base": {"canvas_pos": {"x": 0.5, "y": 0.5}},
             "state_timeline": [{"tick": 1, "scene_id": "SC_0001", "location_id": "L1",
                                 "viz_state": {"color": "#222222"}}]}],
        "edges": [],
    }
    project.update(overrides)
    return project


# --- loader -----------------------------------------------------------------

def test_loader_parses_shipped_js_with_concat(demo):
    assert demo["schema"] == "ndstg/4.0-demo"
    assert len(demo["ticks"]) == 20 and len(demo["scenes"]) == 12
    assert len(demo["entities"]) == 20 and len(demo["edges"]) == 17
    assert demo["ticks"][1]["summary"].startswith("安眠药入睡做梦")


def test_loader_directory_manifest_and_shards(tmp_path):
    (tmp_path / "manifest.json").write_text(json.dumps(
        {"project_meta": {"title": "目录工程"}, "schema": "ndstg/dir"}, ensure_ascii=False),
        encoding="utf-8")
    (tmp_path / "shards").mkdir()
    (tmp_path / "shards" / "a.json").write_text(json.dumps(
        {"entities": [{"entity_id": "E1"}]}, ensure_ascii=False), encoding="utf-8")
    (tmp_path / "shards" / "scene.json").write_text(json.dumps(
        [{"scene_id": "SC_0001", "tick_range": [1, 1]}], ensure_ascii=False), encoding="utf-8")
    got = ndstg.load_project(tmp_path)
    assert got["project"]["title"] == "目录工程"
    assert [e["entity_id"] for e in got["entities"]] == ["E1"]
    assert got["scenes"][0]["scene_id"] == "SC_0001"


def test_loader_single_json_file(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    assert ndstg.validate_project(ndstg.load_project(f)) == []


def test_loader_missing_path_raises():
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project("definitely/not/here.js")


# --- validate: shipped data -------------------------------------------------

def test_validate_flags_spatial_wrong_endpoint_on_shipped_data(demo):
    hits = _issues(demo, "NDSTG_SPATIAL_ENDPOINTS")
    assert [(h.get("edge_id"), h.get("entity_id")) for h in hits] == [("EDGE_SPATIAL_003", "ENT_QINGLING")]


def test_validate_flags_non_enum_directions_on_shipped_data(demo):
    hits = _issues(demo, "NDSTG_DIRECTION")
    assert len(hits) == 14
    assert {h["edge_id"] for h in hits} == {f"EDGE_INT_{n:03d}" for n in range(1, 15)}


def test_validate_warns_participant_without_state_on_shipped_data(demo):
    hits = {(h.get("scene_id"), h.get("entity_id")) for h in _issues(demo, "NDSTG_PARTICIPANT_STATE")}
    assert hits == {("SC_0004", "ENT_GAOYANG"), ("SC_0005", "ENT_GAOYANG"),
                    ("SC_0007", "ENT_GAOYANG"), ("SC_0010", "ENT_GAOYANG"),
                    ("SC_0011", "ENT_GAOYANG")}
    assert all(h["level"] == "WARN" for h in _issues(demo, "NDSTG_PARTICIPANT_STATE"))


def test_validate_warns_location_drift_on_shipped_data(demo):
    hits = {(h.get("entity_id"), h.get("tick")) for h in _issues(demo, "NDSTG_LOCATION_DRIFT")}
    assert hits == {("ENT_GAOYANG", 2), ("ENT_HUANGQI", 8)}
    assert all(h["level"] == "WARN" for h in _issues(demo, "NDSTG_LOCATION_DRIFT"))


def test_validate_passes_core_invariants_on_shipped_data(demo):
    failed_checks = {i["check"] for i in ndstg.validate_project(demo) if i["level"] == "FAIL"}
    assert failed_checks == {"NDSTG_SPATIAL_ENDPOINTS", "NDSTG_DIRECTION"}
    for check in ("NDSTG_TICK_SEQUENCE", "NDSTG_TICK_ENTITY", "NDSTG_TICK_EDGE",
                  "NDSTG_SCENE_PARTITION", "NDSTG_CHAPTER_UNION", "NDSTG_LIFESPAN",
                  "NDSTG_SOURCE_CHAPTERS", "NDSTG_STATE_TICK", "NDSTG_STATE_SCENE"):
        assert _issues(demo, check) == [], check


def test_validate_minimal_project_is_clean():
    assert ndstg.validate_project(_minimal_project()) == []


def test_validate_catches_each_broken_invariant():
    broken = _minimal_project()
    broken["ticks"] = []
    assert _issues(broken, "NDSTG_TICK_SEQUENCE")[0]["level"] == "FAIL"

    broken = _minimal_project()
    broken["entities"][0]["state_timeline"][0]["location_id"] = "E1"
    assert _issues(broken, "NDSTG_STATE_LOCATION")

    broken = _minimal_project()
    broken["entities"][0]["entity_type"] = "alien"
    assert _issues(broken, "NDSTG_ENTITY_TYPE")

    broken = _minimal_project(scenes=[{"scene_id": "SC_0001", "tick_range": [2, 2],
                                       "primary_location_id": "L1", "participant_ids": ["E1"],
                                       "source_chapters": [1]}])
    assert _issues(broken, "NDSTG_STATE_SCENE")
    assert _issues(broken, "NDSTG_SCENE_PARTITION")

    broken = _minimal_project()
    broken["chapters"][0]["tick_range"] = [1, 9]
    assert _issues(broken, "NDSTG_CHAPTER_UNION")

    broken = _minimal_project()
    broken["scenes"][0]["source_chapters"] = [99]
    assert _issues(broken, "NDSTG_SOURCE_CHAPTERS")

    broken = _minimal_project()
    broken["entities"][0]["lifespan_ticks"] = [1, 5]
    assert _issues(broken, "NDSTG_LIFESPAN")


# --- exits and JSON shape ---------------------------------------------------

def test_validate_exit_codes(tmp_path):
    good = tmp_path / "good.json"
    good.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    assert ndstg.cmd_validate(str(good), False, io.StringIO()) == 0
    broken = tmp_path / "broken.json"
    broken.write_text(json.dumps(_minimal_project(ticks=[])), encoding="utf-8")
    assert ndstg.cmd_validate(str(broken), False, io.StringIO()) == 1
    assert ndstg.cmd_validate(str(tmp_path / "nope.js"), False, io.StringIO()) == 1


def test_validate_json_parses_and_reports_fail(tmp_path):
    out = io.StringIO()
    rc = ndstg.cmd_validate(str(DATA_JS), True, out)
    assert rc == 1
    payload = json.loads(out.getvalue())
    assert payload["counts"]["FAIL"] == 15
    assert payload["ok"] is False
    assert "NDSTG_TICK_SEQUENCE" in payload["passed_checks"]
    assert any(i.get("edge_id") == "EDGE_SPATIAL_003" for i in payload["issues"])


def test_validate_json_load_failure_has_no_passes():
    out = io.StringIO()
    assert ndstg.cmd_validate("definitely/not/here.js", True, out) == 1
    payload = json.loads(out.getvalue())
    assert payload["passed_checks"] == []
    assert payload["issues"][0]["check"] == "NDSTG_LOAD"


def test_validate_malformed_never_tracebacks(tmp_path):
    for name, text in (("bad.js", 'window.freehandNdstgDemo = {"entities": [{"entity_id": 1}]};'),
                       ("bad.json", "not json at all"),
                       ("empty.js", "nothing here")):
        f = tmp_path / name
        f.write_text(text, encoding="utf-8")
        out = io.StringIO()
        assert ndstg.cmd_validate(str(f), False, out) in (0, 1)
        assert "Traceback" not in out.getvalue()
        assert "FAIL" in out.getvalue()


def test_validate_only_warnings_exit_zero(demo):
    # Shipped data minus its two FAIL classes (edges dropped, ticks unclaim them)
    # leaves only WARNs, and cmd_validate must then exit 0.
    warned = {"project": demo["project"], "entities": demo["entities"], "scenes": demo["scenes"],
              "chapters": demo["chapters"], "edges": [],
              "ticks": [{**t, "changed_edges": []} for t in demo["ticks"]]}
    assert {i["level"] for i in ndstg.validate_project(warned)} == {"WARN"}


# --- eval -------------------------------------------------------------------

def test_eval_slice_on_shipped_data(demo):
    at5 = ndstg.eval_slice(demo, 5)
    assert at5["scene_id"] == "SC_0002"
    by_id = {r["entity_id"]: r for r in at5["entities"]}
    assert by_id["ENT_LIWEIWEI"]["status"] == "active"
    assert by_id["ENT_LIWEIWEI"]["state_tick"] == 5
    assert by_id["ENT_PATIENT"]["faded"] is True
    assert by_id["ENT_HUANGQI"]["status"] == "not-yet"
    at20 = ndstg.eval_slice(demo)
    by_id20 = {r["entity_id"]: r for r in at20["entities"]}
    assert by_id20["ENT_LIWEIWEI"]["faded"] is True
    assert at20["scene_id"] == "SC_0012"
    sc2 = next(s for s in at20["scenes"] if s["scene_id"] == "SC_0002")
    assert next(p for p in sc2["participants"] if p["entity_id"] == "ENT_GAOYANG")["consistent"] is False


def test_eval_json_and_text(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_eval(str(f), None, True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["tick"] == 1 and payload["entities"][0]["entity_id"] == "E1"
    text_out = io.StringIO()
    assert ndstg.cmd_eval(str(f), 1, False, text_out) == 0
    assert "state@1" in text_out.getvalue()


def test_eval_missing_file_json():
    out = io.StringIO()
    assert ndstg.cmd_eval("definitely/not/here.js", None, True, out) == 1
    assert json.loads(out.getvalue())["ok"] is False


# --- audit ------------------------------------------------------------------

_CHAPTER_1 = "第1章 测试\n\n高阳走进教室，妹妹在等他。奶奶说：只有觉醒者不会死。\n他握紧铁盒里的纸条，枪声响起，妹妹笑了，奶奶也笑了。\n"
_CHAPTER_2 = "第2章 测试\n\n妹妹又来了，奶奶也来了，高阳的妈妈和爸爸在门口。\n那把匕首必须收好，只有他知道比例，妹妹点头，奶奶点头。\n他说：我们做个交易吧。\n"


@pytest.fixture()
def chapters_dir(tmp_path: Path) -> Path:
    (tmp_path / "chapter1_content.txt").write_text(_CHAPTER_1, encoding="utf-8")
    (tmp_path / "chapter2_content.txt").write_text(_CHAPTER_2, encoding="utf-8")
    return tmp_path


def test_audit_candidates_against_minimal_project(chapters_dir):
    result = ndstg.audit_candidates(_minimal_project(), chapters_dir, 1, 2)
    names = {c["name"] for c in result["person_candidates"]}
    # 高阳/甲 are known; kinship and frequent unnamed names surface as candidates.
    assert "高阳" not in names
    assert {"妹妹", "奶奶"} <= names
    assert result["prop_hits"]["铁盒"]["count"] == 1
    assert result["prop_hits"]["匕首"]["hits"][0]["chapter"] == 2
    rule_texts = " ".join(r["text"] for r in result["rule_lines"])
    assert "比例" in rule_texts and "只有" in rule_texts
    assert any("交易" in r["text"] for r in result["event_lines"])
    assert result["missing_chapters"] == []


def test_audit_exit_zero_and_json(chapters_dir, tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-2", None, True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["ok"] is True and payload["chapters"] == [1, 2]
    missing_out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-9", None, False, missing_out) == 0
    assert "missing=[3, 4, 5, 6, 7, 8, 9]" in missing_out.getvalue()


def test_audit_bad_range_is_usage_error():
    out = io.StringIO()
    assert ndstg.cmd_audit("x.js", "somedir:9-1", None, False, out) == 2


def test_chapters_spec_parsing(tmp_path):
    assert ndstg.parse_chapters_spec("contents:1-10") == (Path("contents"), 1, 10)
    assert ndstg.parse_chapters_spec("contents:3") == (Path("contents"), 3, 3)
    (tmp_path / "chapter2_content.txt").write_text("x", encoding="utf-8")
    (tmp_path / "chapter5_content.txt").write_text("x", encoding="utf-8")
    assert ndstg.parse_chapters_spec(str(tmp_path)) == (tmp_path, 2, 5)


def test_cli_dispatch(tmp_path, monkeypatch):
    from freehand import cli  # noqa: PLC0415
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    monkeypatch.setenv("FREEHAND_HOME", str(tmp_path / "home"))
    assert cli.main(["ndstg", "validate", str(f)]) == 0
    assert cli.main(["ndstg", "validate", str(DATA_JS)]) == 1
    assert cli.main(["ndstg", "eval", str(f), "--tick", "1"]) == 0
    assert cli.main(["ndstg"]) == 2
