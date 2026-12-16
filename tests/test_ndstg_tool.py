"""NDSTG CLI tooling: validate / eval / audit against shipped data and fixtures.

Offline only. The shipped demo payload is read from `src/freehand/web/ndstg-data.js`
through `freehand.ndstg` itself (the loader under test); no model API is called.
New tests live here rather than in `test_ndstg_panel.py` (that file keeps the
panel's shipped-JS helper coverage); the brief allows either home.
"""
from __future__ import annotations

import copy
import io
import json
import time
from pathlib import Path

import pytest

from freehand import ndstg
from freehand.server import __file__ as _server_file  # noqa: PLC0415  (path anchor only)

DATA_JS = Path(_server_file).parent / "web" / "ndstg-data.js"
ROOT = Path(__file__).parent.parent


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
            {"entity_id": "E1", "canonical_name": "甲", "entity_type": "character", "aliases": [],
             "lifespan_ticks": [1, 1], "viz_base": {"canvas_pos": {"x": 0.1, "y": 0.1}},
             "state_timeline": [{"tick": 1, "scene_id": "SC_0001", "location_id": "L1",
                                 "viz_state": {"color": "#111111"}}]},
            {"entity_id": "L1", "canonical_name": "地", "entity_type": "location", "aliases": [],
             "lifespan_ticks": [1, 1], "viz_base": {"canvas_pos": {"x": 0.5, "y": 0.5}},
             "state_timeline": [{"tick": 1, "scene_id": "SC_0001", "location_id": "L1",
                                 "viz_state": {"color": "#222222"}}]}],
        "edges": [{"edge_id": "G1", "source_id": "E1", "target_id": "L1",
                   "edge_category": "entity_interaction", "viz_edge": {"color": "#333333"},
                   "state_timeline": [{"tick": 1, "scene_id": "SC_0001", "direction": "directed"}]}],
    }
    project["ticks"][0]["changed_edges"] = ["G1"]
    project.update(overrides)
    return project


def _assert_fail(project: dict, check: str):
    hits = _issues(project, check)
    assert hits, f"expected {check} issues, got none"
    assert all(h["level"] == "FAIL" for h in hits), hits
    assert all(h["check"] == check for h in hits)


# --- loader -----------------------------------------------------------------

def test_loader_parses_shipped_js_with_concat(demo):
    assert demo["schema"] == "ndstg/4.0-demo"
    assert len(demo["ticks"]) == 20 and len(demo["scenes"]) == 12
    assert len(demo["chapters"]) == 10
    assert len(demo["entities"]) == 49 and len(demo["edges"]) == 33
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
    assert got["_loader_notes"] == []


def test_loader_directory_manifest_embedded_lists_not_double_merged(tmp_path):
    (tmp_path / "manifest.json").write_text(json.dumps(
        {"project_meta": {"title": "内嵌"}, "entities": [{"entity_id": "E1"}]}, ensure_ascii=False),
        encoding="utf-8")
    got = ndstg.load_project(tmp_path)
    assert [e["entity_id"] for e in got["entities"]] == ["E1"]  # merged once, not twice


def test_loader_single_json_file(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    assert ndstg.validate_project(ndstg.load_project(f)) == []


def test_loader_missing_path_raises():
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project("definitely/not/here.js")


def test_loader_js_decoys_and_case(tmp_path):
    # Decoy assignment inside a string must not win; real NDSTG assignment does.
    decoy = tmp_path / "decoy.js"
    decoy.write_text('window.fake = {"x": "window.real = {\\"entities\\": []}"};\n'
                     'window.real = {"entities": [{"entity_id": "E1"}]};', encoding="utf-8")
    assert [e["entity_id"] for e in ndstg.load_project(decoy)["entities"]] == ["E1"]
    # Comment decoy likewise.
    comment = tmp_path / "c.js"
    comment.write_text('// window.fake = {}\nwindow.real = {"entities": [{"entity_id": "E2"}]};',
                       encoding="utf-8")
    assert [e["entity_id"] for e in ndstg.load_project(comment)["entities"]] == ["E2"]
    # Uppercase .JS suffix still parses as JS.
    upper = tmp_path / "UP.JS"
    upper.write_text('window.demo = {"entities": [{"entity_id": "E3"}]};', encoding="utf-8")
    assert [e["entity_id"] for e in ndstg.load_project(upper)["entities"]] == ["E3"]


def test_loader_js_braces_in_strings_and_unterminated(tmp_path):
    f = tmp_path / "b.js"
    f.write_text('window.demo = {"entities": [{"entity_id": "E{1}", "note": "a}b\\"c"}]};',
                 encoding="utf-8")
    assert ndstg.load_project(f)["entities"][0]["entity_id"] == "E{1}"
    bad = tmp_path / "bad.js"
    bad.write_text('window.demo = {"entities": [', encoding="utf-8")
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(bad)


def test_loader_no_recognized_lists_raises(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps({"hello": "world"}), encoding="utf-8")
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(f)
    for name, text in (("n.json", "42"), ("s.json", '"text"'), ("z.json", "null")):
        g = tmp_path / name
        g.write_text(text, encoding="utf-8")
        with pytest.raises(ndstg.NdstgError):
            ndstg.load_project(g)


def test_loader_classify_list_each_kind(tmp_path):
    rows = {
        "ticks": [{"tick": 1, "scene_id": "S"}],
        "chapters": [{"chapter_id": "CH_1"}],
        "edges": [{"edge_id": "G1"}],
        "entities": [{"entity_id": "E1"}],
        "scenes": [{"scene_id": "S", "tick_range": [1, 1]}],
    }
    for key, value in rows.items():
        f = tmp_path / f"{key}.json"
        f.write_text(json.dumps(value), encoding="utf-8")
        got = ndstg.load_project(f)
        assert len(got[key]) == 1, key


def test_loader_mixed_bare_list_notes_unclassified(tmp_path):
    f = tmp_path / "mix.json"
    f.write_text(json.dumps([{"entity_id": "E1"}, {"unknown": 1}, 42]), encoding="utf-8")
    got = ndstg.load_project(f)
    assert [e["entity_id"] for e in got["entities"]] == ["E1"]
    assert len(got["_loader_notes"]) == 2
    issues = ndstg.validate_project(got)
    assert any(i["check"] == "NDSTG_LOAD" and i["level"] == "WARN" for i in issues)


def test_loader_invalid_shard_and_manifest_less(tmp_path):
    (tmp_path / "shards").mkdir()
    (tmp_path / "shards" / "bad.json").write_text("{not json", encoding="utf-8")
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(tmp_path)
    # Manifest-less directory with a usable shard loads fine.
    ok = tmp_path / "ok"
    (ok / "shards").mkdir(parents=True)
    (ok / "shards" / "a.json").write_text(json.dumps({"entities": [{"entity_id": "E1"}]}),
                                          encoding="utf-8")
    assert ndstg.load_project(ok)["entities"][0]["entity_id"] == "E1"
    # Empty directory raises.
    empty = tmp_path / "empty"
    empty.mkdir()
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(empty)
    # Shards present but zero NDSTG rows raises.
    zero = tmp_path / "zero"
    (zero / "shards").mkdir(parents=True)
    (zero / "shards" / "a.json").write_text(json.dumps({"unrelated": []}), encoding="utf-8")
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(zero)


def test_loader_excludes_snapshots_and_outside_symlink(tmp_path):
    root = tmp_path / "proj"
    (root / "snapshots").mkdir(parents=True)
    (root / "shards").mkdir()
    (root / "shards" / "a.json").write_text(json.dumps({"entities": [{"entity_id": "E1"}]}),
                                            encoding="utf-8")
    (root / "snapshots" / "old.json").write_text(json.dumps({"entities": [{"entity_id": "OLD"}]}),
                                                 encoding="utf-8")
    outside = tmp_path / "outside.json"
    outside.write_text(json.dumps({"entities": [{"entity_id": "OUT"}]}), encoding="utf-8")
    (root / "shards" / "link.json").symlink_to(outside)
    got = ndstg.load_project(root)
    assert [e["entity_id"] for e in got["entities"]] == ["E1"]
    assert any("snapshots" in n for n in got["_loader_notes"])
    assert any("outside" in n for n in got["_loader_notes"])


def test_loader_conflicting_meta_noted(tmp_path):
    (tmp_path / "manifest.json").write_text(json.dumps(
        {"project_meta": {"title": "一"}, "entities": [{"entity_id": "E1"}]}, ensure_ascii=False),
        encoding="utf-8")
    (tmp_path / "shards").mkdir()
    (tmp_path / "shards" / "a.json").write_text(json.dumps(
        {"project_meta": {"title": "二"}, "schema": "other"}), encoding="utf-8")
    got = ndstg.load_project(tmp_path)
    assert got["project"]["title"] == "一"
    assert any("conflicting" in n for n in got["_loader_notes"])


def test_loader_deep_nesting_no_recursion_leak(tmp_path):
    f = tmp_path / "deep.json"
    f.write_text("[" * 5000 + "]" * 5000, encoding="utf-8")
    with pytest.raises(ndstg.NdstgError):
        ndstg.load_project(f)


# --- validate: shipped data -------------------------------------------------

def test_shipped_data_has_no_spatial_endpoint_failures(demo):
    assert _issues(demo, "NDSTG_SPATIAL_ENDPOINTS") == []


def test_shipped_data_has_no_non_enum_directions(demo):
    assert _issues(demo, "NDSTG_DIRECTION") == []


def test_shipped_data_has_no_participant_state_warns(demo):
    assert _issues(demo, "NDSTG_PARTICIPANT_STATE") == []


def test_shipped_data_has_no_location_drift_warns(demo):
    assert _issues(demo, "NDSTG_LOCATION_DRIFT") == []


def test_shipped_data_has_no_viz_warns(demo):
    assert _issues(demo, "NDSTG_VIZ") == []


def test_validate_passes_core_invariants_on_shipped_data(demo):
    issues = ndstg.validate_project(demo)
    assert issues == []
    summary = ndstg._summarize(issues, getattr(ndstg.validate_project, "last_ran", set()))
    assert summary["PASS"] == 24 and summary["WARN"] == 0 and summary["FAIL"] == 0
    assert summary["checks"] == {"PASS": 24, "WARN": 0, "FAIL": 0, "not_run": 0}
    assert summary["issues"] == {"WARN": 0, "FAIL": 0}
    for check in ("NDSTG_TICK_SEQUENCE", "NDSTG_TICK_ENTITY", "NDSTG_TICK_EDGE",
                  "NDSTG_SCENE_PARTITION", "NDSTG_CHAPTER_UNION", "NDSTG_LIFESPAN",
                  "NDSTG_SOURCE_CHAPTERS", "NDSTG_STATE_TICK", "NDSTG_STATE_SCENE"):
        assert _issues(demo, check) == [], check


def test_validate_minimal_project_is_clean():
    assert ndstg.validate_project(_minimal_project()) == []


# --- validate: parametrized mutations, one per FAIL check -------------------

def _mutate(fn):
    project = _minimal_project()
    fn(project)
    return project


_MUTATIONS = [
    ("NDSTG_DUP_ID", lambda p: p["entities"].append(copy.deepcopy(p["entities"][0]))),
    ("NDSTG_ENTITY_TYPE", lambda p: p["entities"][0].update(entity_type="alien")),
    ("NDSTG_TICK_SEQUENCE", lambda p: p.update(ticks=[])),
    ("NDSTG_TICK_SEQUENCE", lambda p: p["ticks"].append(
        {"tick": 1, "scene_id": "SC_0001", "changed_entities": [], "changed_edges": []})),
    ("NDSTG_TICK_SEQUENCE", lambda p: p["ticks"][0].update(tick="1")),
    ("NDSTG_TICK_SEQUENCE", lambda p: p["ticks"][0].update(tick=True)),
    ("NDSTG_LIFESPAN", lambda p: p["entities"][0].update(lifespan_ticks=[1, 5])),
    ("NDSTG_LIFESPAN", lambda p: p["entities"][0].update(state_timeline=[])),
    ("NDSTG_LIFESPAN", lambda p: p["entities"][0]["state_timeline"].append(
        {"tick": 1, "scene_id": "SC_0001", "location_id": "L1", "viz_state": {"color": "#111111"}})),
    ("NDSTG_STATE_TICK", lambda p: p["entities"][0]["state_timeline"][0].update(tick=9)),
    ("NDSTG_STATE_LOCATION", lambda p: p["entities"][0]["state_timeline"][0].update(location_id="E1")),
    ("NDSTG_STATE_LOCATION", lambda p: p["entities"][0]["state_timeline"][0].pop("location_id")),
    ("NDSTG_STATE_SCENE", lambda p: p["entities"][0]["state_timeline"][0].update(scene_id="SC_NOPE")),
    ("NDSTG_PRIMARY_LOCATION", lambda p: p["scenes"][0].update(primary_location_id="E1")),
    ("NDSTG_PRIMARY_LOCATION", lambda p: p["scenes"][0].update(primary_location_id=["L1"])),
    ("NDSTG_PARTICIPANT_REF", lambda p: p["scenes"][0].update(participant_ids=["E1", "GHOST"])),
    ("NDSTG_CHAPTER_UNION", lambda p: p["chapters"][0].update(tick_range=[1, 9])),
    ("NDSTG_CHAPTER_UNION", lambda p: p["chapters"][0].update(scene_ids=[])),
    ("NDSTG_CHAPTER_UNION", lambda p: p["chapters"][0].update(scene_ids=["SC_GHOST"])),
    ("NDSTG_SOURCE_CHAPTERS", lambda p: p["scenes"][0].update(source_chapters=[99])),
    ("NDSTG_SOURCE_CHAPTERS", lambda p: p["scenes"][0].update(source_chapters=["1"])),
    ("NDSTG_SOURCE_CHAPTERS", lambda p: p["scenes"][0].update(source_chapters=[0])),
    ("NDSTG_CHAPTER_NUMBER", lambda p: p["chapters"][0].update(chapter_id="CH_X", source_chapter=None)),
    ("NDSTG_CHAPTER_NUMBER", lambda p: p["chapters"].append(
        {"chapter_id": "CH_0001B", "tick_range": [1, 1], "scene_ids": ["SC_0001"]})),
    ("NDSTG_EDGE_CATEGORY", lambda p: p["edges"][0].update(edge_category="spatial_topolog")),
    ("NDSTG_EDGE_CATEGORY", lambda p: p["edges"][0].pop("edge_category")),
    ("NDSTG_SPATIAL_ENDPOINTS", lambda p: p["edges"][0].update(
        edge_category="spatial_topology", target_id="E1")),
    ("NDSTG_DIRECTION", lambda p: p["edges"][0].update(direction="E1->L1")),
    ("NDSTG_DIRECTION", lambda p: p["edges"][0]["state_timeline"][0].update(direction="E1->L1")),
    ("NDSTG_DIRECTION", lambda p: p["edges"][0]["state_timeline"][0].update(direction=["directed"])),
]


@pytest.mark.parametrize("check,mutate", _MUTATIONS, ids=[c for c, _ in _MUTATIONS])
def test_validate_mutation_fails(check, mutate):
    _assert_fail(_mutate(mutate), check)


def test_validate_tick_entity_both_directions():
    # Tick claims an entity with no state point.
    p = _minimal_project()
    p["ticks"][0]["changed_entities"] = ["E1", "L1", "GHOST"]
    hits = _issues(p, "NDSTG_TICK_ENTITY")
    assert hits and all(h["level"] == "FAIL" and h.get("entity_id") == "GHOST" for h in hits)
    # State point not claimed by its tick.
    p2 = _minimal_project()
    p2["ticks"][0]["changed_entities"] = ["L1"]
    hits2 = _issues(p2, "NDSTG_TICK_ENTITY")
    assert hits2 and all(h["level"] == "FAIL" for h in hits2)


def test_validate_tick_edge_both_directions():
    p = _minimal_project()
    p["ticks"][0]["changed_edges"] = ["G1", "GHOST"]
    hits = _issues(p, "NDSTG_TICK_EDGE")
    assert hits and all(h["level"] == "FAIL" for h in hits)
    p2 = _minimal_project()
    p2["ticks"][0]["changed_edges"] = []
    hits2 = _issues(p2, "NDSTG_TICK_EDGE")
    assert hits2 and all(h["level"] == "FAIL" for h in hits2)


def test_validate_scene_partition_subbranches():
    # Inverted range.
    p = _minimal_project()
    p["scenes"][0]["tick_range"] = [2, 1]
    _assert_fail(p, "NDSTG_SCENE_PARTITION")
    # Overlap: scene starts before expected.
    p2 = _minimal_project()
    p2["ticks"].append({"tick": 2, "scene_id": "SC_0001", "changed_entities": [], "changed_edges": []})
    p2["scenes"][0]["tick_range"] = [1, 2]
    p2["scenes"].append({"scene_id": "SC_0002", "tick_range": [2, 2], "primary_location_id": "L1",
                         "participant_ids": [], "source_chapters": [1]})
    _assert_fail(p2, "NDSTG_SCENE_PARTITION")
    # End gap: scenes end before ticks end.
    p3 = _minimal_project()
    p3["scenes"][0]["tick_range"] = [1, 1]
    p3["ticks"].append({"tick": 2, "scene_id": "SC_0001", "changed_entities": [], "changed_edges": []})
    _assert_fail(p3, "NDSTG_SCENE_PARTITION")
    # Malformed range.
    p4 = _minimal_project()
    p4["scenes"][0]["tick_range"] = "1-1"
    _assert_fail(p4, "NDSTG_SCENE_PARTITION")
    # Dangling tick scene.
    p5 = _minimal_project()
    p5["ticks"][0]["scene_id"] = "SC_GHOST"
    _assert_fail(p5, "NDSTG_SCENE_PARTITION")


def test_validate_tick_gap_summarized_and_fast():
    big = {"ticks": [{"tick": 1, "scene_id": "S", "changed_entities": [], "changed_edges": []},
                      {"tick": 10 ** 6, "scene_id": "S", "changed_entities": [], "changed_edges": []}],
           "scenes": [{"scene_id": "S", "tick_range": [1, 10 ** 6], "primary_location_id": "L",
                       "participant_ids": [], "source_chapters": [1]}],
           "chapters": [{"chapter_id": "CH_0001", "source_chapter": 1, "tick_range": [1, 10 ** 6],
                         "scene_ids": ["S"]}],
           "entities": [{"entity_id": "L", "entity_type": "location", "lifespan_ticks": [1, 10 ** 6],
                         "viz_base": {},
                         "state_timeline": [{"tick": 1, "scene_id": "S", "location_id": "L",
                                             "viz_state": {"color": "#111111"}},
                                            {"tick": 10 ** 6, "scene_id": "S", "location_id": "L",
                                             "viz_state": {"color": "#111111"}}]}],
           "edges": []}
    start = time.time()
    hits = _issues(big, "NDSTG_TICK_SEQUENCE")
    assert time.time() - start < 2
    assert len(hits) == 1 and "999998" in hits[0]["message"] and hits[0]["level"] == "FAIL"


def test_validate_viz_branches_warn():
    p = _minimal_project()
    p["entities"][0].pop("viz_base")
    hits = [h for h in _issues(p, "NDSTG_VIZ") if "viz_base" in h["message"]]
    assert hits and all(h["level"] == "WARN" for h in hits)
    p2 = _minimal_project()
    p2["entities"][0]["state_timeline"][0]["viz_state"] = {"color": 123}
    hits2 = _issues(p2, "NDSTG_VIZ")
    assert hits2 and all(h["level"] == "WARN" for h in hits2)
    p3 = _minimal_project()
    p3["edges"][0].pop("viz_edge")
    hits3 = [h for h in _issues(p3, "NDSTG_VIZ") if h.get("edge_id") == "G1"]
    assert hits3 and all(h["level"] == "WARN" for h in hits3)


def test_validate_direction_absent_is_not_run_not_pass():
    p = _minimal_project()
    p["edges"][0].pop("direction", None)
    p["edges"][0]["state_timeline"][0].pop("direction")
    out = io.StringIO()
    assert ndstg.cmd_validate(_write(p), True, out) == 0
    payload = json.loads(out.getvalue())
    assert "NDSTG_DIRECTION" in payload["not_run_checks"]
    assert "NDSTG_DIRECTION" not in payload["passed_checks"]


def _write(project: dict, name: str = "p.json") -> str:
    import tempfile
    f = Path(tempfile.mkdtemp()) / name
    f.write_text(json.dumps(project), encoding="utf-8")
    return str(f)


# --- exits and JSON shape ---------------------------------------------------

def test_validate_exit_codes(tmp_path):
    good = tmp_path / "good.json"
    good.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    assert ndstg.cmd_validate(str(good), False, io.StringIO()) == 0
    broken = tmp_path / "broken.json"
    broken.write_text(json.dumps(_minimal_project(ticks=[])), encoding="utf-8")
    assert ndstg.cmd_validate(str(broken), False, io.StringIO()) == 1
    assert ndstg.cmd_validate(str(tmp_path / "nope.js"), False, io.StringIO()) == 1


def test_validate_json_parses_and_reports_clean_shipped_data(tmp_path):
    out = io.StringIO()
    rc = ndstg.cmd_validate(str(DATA_JS), True, out)
    assert rc == 0
    assert out.getvalue().count("\n") == 1  # single-line JSON
    payload = json.loads(out.getvalue())
    assert payload["counts"]["PASS"] == 24
    assert payload["counts"]["WARN"] == 0
    assert payload["counts"]["FAIL"] == 0
    assert payload["counts"]["checks"] == {"PASS": 24, "WARN": 0, "FAIL": 0, "not_run": 0}
    assert payload["counts"]["issues"] == {"WARN": 0, "FAIL": 0}
    assert payload["ok"] is True
    assert "NDSTG_TICK_SEQUENCE" in payload["passed_checks"]
    assert payload["failed_checks"] == []
    assert payload["issues"] == []


def test_validate_json_clean_ok(tmp_path):
    f = tmp_path / "good.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_validate(str(f), True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["ok"] is True and payload["counts"]["FAIL"] == 0
    assert payload["counts"]["issues"] == {"WARN": 0, "FAIL": 0}


def test_validate_json_load_failure_has_no_passes():
    out = io.StringIO()
    assert ndstg.cmd_validate("definitely/not/here.js", True, out) == 1
    payload = json.loads(out.getvalue())
    assert payload["passed_checks"] == []
    assert payload["counts"]["PASS"] == 0
    assert payload["issues"][0]["check"] == "NDSTG_LOAD"


@pytest.mark.parametrize("project", [
    {"entities": [{"entity_id": 1}]},
    {"ticks": [{"tick": True}], "scenes": [], "chapters": [], "entities": [], "edges": []},
    {"ticks": "nope", "scenes": [], "chapters": [], "entities": [], "edges": []},
    {"ticks": [{"tick": 1, "changed_entities": "E1", "changed_edges": []}],
     "scenes": [{"scene_id": "S"}], "chapters": [], "entities": [], "edges": []},
    {"ticks": [], "scenes": [], "chapters": [], "entities": [{"entity_id": ["X"]}], "edges": []},
    {"ticks": [], "scenes": [], "chapters": [], "entities": [{"entity_id": "E", "aliases": 5,
                                                             "state_timeline": 7}], "edges": []},
    {"ticks": [], "scenes": [], "chapters": [], "entities": [],
     "edges": [{"edge_id": "G", "state_timeline": "x"}]},
    {"ticks": [42, "x", None], "scenes": [None], "chapters": [], "entities": [], "edges": []},
], ids=["nonstr-id", "bool-tick", "str-ticks", "str-changed", "list-id", "int-timelines-aliases",
        "str-edge-timeline", "nondict-rows"])
def test_validate_malformed_projects_never_raise(project):
    issues = ndstg.validate_project(project)
    assert issues and any(i["level"] == "FAIL" for i in issues)
    out = io.StringIO()
    assert ndstg.cmd_validate(_write(project), False, out) == 1
    assert "Traceback" not in out.getvalue() and "FAIL" in out.getvalue()


def test_validate_malformed_files_never_traceback(tmp_path):
    for name, text in (("bad.js", 'window.freehandNdstgDemo = {"entities": [{"entity_id": 1}]};'),
                       ("bad.json", "not json at all"),
                       ("empty.js", "nothing here"),
                       ("int.json", "42"),
                       ("str.json", '"hello"')):
        f = tmp_path / name
        f.write_text(text, encoding="utf-8")
        out = io.StringIO()
        assert ndstg.cmd_validate(str(f), False, out) == 1
        assert "Traceback" not in out.getvalue()
        assert "FAIL" in out.getvalue()


def test_validate_only_warnings_exit_zero_end_to_end(demo):
    # Shipped data is clean; manufacture a WARN (drop one location viz_state,
    # edges dropped and ticks unclaim them) — the command itself must exit 0.
    warned = {"project": demo["project"], "entities": copy.deepcopy(demo["entities"]),
              "scenes": demo["scenes"], "chapters": demo["chapters"], "edges": [],
              "ticks": [{**t, "changed_edges": []} for t in demo["ticks"]]}
    loc = next(e for e in warned["entities"] if e.get("entity_type") == "location")
    loc["state_timeline"][0].pop("viz_state", None)
    assert {i["level"] for i in ndstg.validate_project(warned)} == {"WARN"}
    out = io.StringIO()
    assert ndstg.cmd_validate(_write(warned), False, out) == 0
    assert "0 FAIL" in out.getvalue()


def test_validate_empty_project_claims_no_vacuous_pass():
    out = io.StringIO()
    assert ndstg.cmd_validate(_write({"project": {"title": "empty"}}), True, out) == 1
    payload = json.loads(out.getvalue())
    # Presence checks FAIL; nothing with no records may claim PASS.
    assert payload["passed_checks"] == []
    assert "NDSTG_SCENE_PARTITION" in payload["failed_checks"]


def test_validate_entities_only_state_checks_not_run():
    # Entities exist but no ticks/scenes: STATE_TICK and LOCATION_DRIFT verify
    # nothing and must be not-run, never vacuous PASS.
    only = {"entities": [{"entity_id": "E1", "entity_type": "character", "aliases": [],
                          "lifespan_ticks": [1, 1], "viz_base": {},
                          "state_timeline": [{"tick": 1, "scene_id": "S?",
                                              "location_id": "L?",
                                              "viz_state": {"color": "#111111"}}]}]}
    out = io.StringIO()
    ndstg.cmd_validate(_write(only), True, out)
    payload = json.loads(out.getvalue())
    assert "NDSTG_STATE_TICK" not in payload["passed_checks"]
    assert "NDSTG_LOCATION_DRIFT" not in payload["passed_checks"]
    assert "NDSTG_STATE_TICK" in payload["not_run_checks"]
    assert "NDSTG_LOCATION_DRIFT" in payload["not_run_checks"]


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
    assert by_id20["ENT_LIWEIWEI"]["state_tick"] == 5  # direct carry-forward
    assert at20["scene_id"] == "SC_0012"
    assert at20["max_tick"] == 20 and at20["min_tick"] == 1
    sc2 = next(s for s in at20["scenes"] if s["scene_id"] == "SC_0002")
    gy = next(p for p in sc2["participants"] if p["entity_id"] == "ENT_GAOYANG")
    assert gy["consistent"] is False and gy["has_state"] is True
    assert gy["locations"] == ["LOC_DAWAN_PLAZA", "LOC_NIGHT_ROAD"]


def test_eval_unknown_participant_and_string_participants():
    p = _minimal_project()
    p["scenes"][0]["participant_ids"] = ["E1", "GHOST", 42]
    result = ndstg.eval_slice(p, 1)
    parts = {str(x["entity_id"]): x for x in result["scenes"][0]["participants"]}
    assert parts["GHOST"]["has_state"] is False
    assert parts["GHOST"]["locations"] == [] and parts["GHOST"]["consistent"] is None
    p2 = _minimal_project()
    p2["scenes"][0]["participant_ids"] = "E1"  # string: guarded, not iterated charwise
    assert ndstg.eval_slice(p2, 1)["scenes"][0]["participants"] == []
    # No-location participant: consistent null, has_state separate.
    p3 = _minimal_project()
    p3["entities"] = [e for e in p3["entities"] if e["entity_id"] == "L1"]
    p3["scenes"][0]["participant_ids"] = ["L1"]
    part = ndstg.eval_slice(p3, 1)["scenes"][0]["participants"][0]
    assert part["has_state"] is True and part["consistent"] is True


def test_eval_consistent_true_case():
    result = ndstg.eval_slice(_minimal_project(), 1)
    part = result["scenes"][0]["participants"][0]
    assert part["consistent"] is True and part["locations"] == ["L1"]


def test_eval_tick_out_of_range(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_eval(str(f), 99, False, out) == 1
    assert "outside" in out.getvalue()
    out_j = io.StringIO()
    assert ndstg.cmd_eval(str(f), 0, True, out_j) == 1
    payload = json.loads(out_j.getvalue())
    assert payload["ok"] is False and "error" in payload
    # Empty project errors too.
    empty = tmp_path / "empty.json"
    empty.write_text(json.dumps({"project": {"title": "x"}}), encoding="utf-8")
    assert ndstg.cmd_eval(str(empty), None, False, io.StringIO()) == 1


def test_eval_malformed_lifespan_noted():
    p = _minimal_project()
    p["entities"][0]["lifespan_ticks"] = "bad"
    row = ndstg.eval_slice(p, 1)["entities"][0]
    assert row["lifespan_note"] and row["faded"] is False


def test_eval_json_and_text(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_eval(str(f), None, True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["ok"] is True and payload["tick"] == 1 and payload["max_tick"] == 1
    assert payload["scene_id"] == "SC_0001"
    assert payload["entities"][0]["entity_id"] == "E1"
    assert payload["entities"][0]["status"] == "active"
    text_out = io.StringIO()
    assert ndstg.cmd_eval(str(f), 1, False, text_out) == 0
    assert "state@1" in text_out.getvalue() and "scene SC_0001" in text_out.getvalue()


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


def test_audit_candidates_exact_set(chapters_dir):
    result = ndstg.audit_candidates(_minimal_project(), chapters_dir, 1, 2)
    names = {c["name"] for c in result["person_candidates"]}
    # Canonical 甲 is known; 高阳 has only 2 hits (<3) so the surname scanner
    # never surfaces it here. Exactly the two kinship terms qualify.
    assert names == {"妹妹", "奶奶"}
    assert result["prop_hits"]["铁盒"]["count"] == 1
    assert result["prop_hits"]["匕首"]["hits"][0]["chapter"] == 2
    rule_texts = " ".join(r["text"] for r in result["rule_lines"])
    assert "比例" in rule_texts and "只有" in rule_texts
    assert any("交易" in r["text"] for r in result["event_lines"])
    assert result["missing_chapters"] == [] and result["missing_count"] == 0


def test_audit_known_name_exclusion_canonical_alias_fragment(tmp_path):
    # 黄警官 is canonical; 黄警 (fragment) and 警官 (suffix) must stay excluded
    # at >=3 hits; aliases exclude too.
    text = "黄警官来了，黄警官走了，黄警官又来了，警官点头，警官摇头，警官笑了。\n" * 1
    text += "小凯来了，小凯走了，小凯又来了。\n"
    d = tmp_path / "ch"
    d.mkdir()
    (d / "chapter1_content.txt").write_text(text, encoding="utf-8")
    project = {"entities": [{"entity_id": "E1", "canonical_name": "黄警官", "aliases": ["小凯"]}]}
    result = ndstg.audit_candidates(project, d, 1, 1)
    names = {c["name"] for c in result["person_candidates"]}
    assert "黄警官" not in names and "黄警" not in names and "警官" not in names
    assert "小凯" not in names


def test_audit_surname_scanner_positive_and_filter(tmp_path):
    # 2-char surname name at >=3 hits surfaces; 的了是也-final fragments filtered.
    text = ("张伟来了，张伟走了，张伟又回来了。\n"
            "刘的来了，刘的走了，刘的又来了。\n")
    d = tmp_path / "ch"
    d.mkdir()
    (d / "chapter1_content.txt").write_text(text, encoding="utf-8")
    result = ndstg.audit_candidates({"entities": []}, d, 1, 1)
    names = {c["name"]: c["count"] for c in result["person_candidates"]}
    assert names.get("张伟", 0) >= 3
    assert "刘的" not in names


def test_audit_exit_zero_and_json(chapters_dir, tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-2", None, True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["ok"] is True and payload["chapters"] == [1, 2]
    assert payload["files_read"] == [1, 2] and payload["missing_chapters"] == []
    missing_out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-9", None, False, missing_out) == 0
    assert "missing_count=7" in missing_out.getvalue()


def test_audit_missing_project_fails_not_promotes(chapters_dir):
    out = io.StringIO()
    assert ndstg.cmd_audit("definitely/not/here.js", f"{chapters_dir}:1-2", None, True, out) == 1
    payload = json.loads(out.getvalue())
    assert payload["ok"] is False and "error" in payload
    assert "person_candidates" not in payload  # never promote unknowns to candidates


def test_audit_nonexistent_chapters_dir_fails(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{tmp_path}/nope:1-3", None, True, out) == 1
    assert json.loads(out.getvalue())["ok"] is False
    # Empty dir + explicit range: nothing read -> failure.
    empty = tmp_path / "empty"
    empty.mkdir()
    assert ndstg.cmd_audit(str(f), f"{empty}:1-3", None, False, io.StringIO()) == 1


def test_audit_bad_chapter_encoding_reported(tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    d = tmp_path / "ch"
    d.mkdir()
    (d / "chapter1_content.txt").write_bytes(b"\xff\xfe bad utf8 \x80")
    (d / "chapter2_content.txt").write_text("妹妹来了，妹妹走了，妹妹又来了。\n", encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{d}:1-2", None, True, out) == 0
    payload = json.loads(out.getvalue())
    assert payload["files_read"] == [2]
    assert payload["chapter_errors"] and payload["chapter_errors"][0]["chapter"] == 1


def test_audit_bad_range_is_usage_error():
    assert ndstg.cmd_audit("x.js", "somedir:9-1", None, False, io.StringIO()) == 2
    assert ndstg.cmd_audit("x.js", ":1-3", None, False, io.StringIO()) == 2
    assert ndstg.cmd_audit("x.js", "contents:0-0", None, False, io.StringIO()) == 2
    assert ndstg.cmd_audit("x.js", "contents:0", None, False, io.StringIO()) == 2


def test_audit_huge_range_finishes_fast(chapters_dir, tmp_path):
    # Regression: explicit 1-10**8 must not iterate the range (text + JSON).
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    for as_json in (False, True):
        out = io.StringIO()
        start = time.time()
        assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-100000000", None, as_json, out) == 0
        assert time.time() - start < 2
    payload = json.loads(out.getvalue())
    assert payload["files_read"] == [1, 2]
    assert payload["missing_count"] == 10 ** 8 - 2
    assert len(payload["missing_chapters"]) == ndstg.AUDIT_RANGE_ENUM_CAP
    assert payload["missing_chapters"][:3] == [3, 4, 5]


def test_audit_is_read_only(chapters_dir, tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    before_mtime = f.stat().st_mtime_ns
    before = f.read_bytes()
    before_files = sorted(p.name for p in chapters_dir.iterdir())
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-2", None, False, io.StringIO()) == 0
    assert f.stat().st_mtime_ns == before_mtime and f.read_bytes() == before
    assert sorted(p.name for p in chapters_dir.iterdir()) == before_files


def test_audit_props_override(chapters_dir, tmp_path):
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    out = io.StringIO()
    assert ndstg.cmd_audit(str(f), f"{chapters_dir}:1-2", "铁盒", True, out) == 0
    payload = json.loads(out.getvalue())
    assert list(payload["prop_hits"]) == ["铁盒"]


def test_chapters_spec_parsing(tmp_path):
    assert ndstg.parse_chapters_spec("contents:1-10") == (Path("contents"), 1, 10)
    assert ndstg.parse_chapters_spec("contents:3") == (Path("contents"), 3, 3)
    (tmp_path / "chapter2_content.txt").write_text("x", encoding="utf-8")
    (tmp_path / "chapter5_content.txt").write_text("x", encoding="utf-8")
    assert ndstg.parse_chapters_spec(str(tmp_path)) == (tmp_path, 2, 5)
    with pytest.raises(ValueError):
        ndstg.parse_chapters_spec(":1-3")
    with pytest.raises(ValueError):
        ndstg.parse_chapters_spec("contents:0-0")
    with pytest.raises(ValueError):
        ndstg.parse_chapters_spec("contents:5-2")


# --- CLI dispatch + workflow files ------------------------------------------

def test_cli_dispatch(tmp_path, monkeypatch):
    from freehand import cli  # noqa: PLC0415
    f = tmp_path / "p.json"
    f.write_text(json.dumps(_minimal_project()), encoding="utf-8")
    monkeypatch.setenv("FREEHAND_HOME", str(tmp_path / "home"))
    assert cli.main(["ndstg", "validate", str(f)]) == 0
    assert cli.main(["ndstg", "validate", str(DATA_JS)]) == 0
    assert cli.main(["ndstg", "eval", str(f), "--tick", "1"]) == 0
    assert cli.main(["ndstg", "eval", str(f), "--tick", "99"]) == 1
    assert cli.main(["ndstg", "audit", str(f), "--chapters", f"{tmp_path}:1-2"]) == 1  # no chapters there
    assert cli.main(["ndstg"]) == 2


# De-case-ified workflow docs (autonomy change): these documents state generic rules
# and decision procedures only. The wordlist lives here, never in the docs themselves:
# book title, cast names/aliases, numbered chapter/scene/tick patterns, case words
# lifted from the previous docs' anecdotes. Generic schema vocabulary (field names,
# `spatially_unified`, `source_chapters`, generic "Tick N" templates) is allowed.
WORKFLOW_DOCS = [
    ROOT / ".freehand" / "skills" / "ndstg" / "SKILL.md",
    ROOT / ".freehand" / "commands" / "ndstg-deconstruct.md",
    ROOT / ".freehand" / "commands" / "ndstg-fix.md",
    ROOT / ".freehand" / "commands" / "ndstg-verify.md",
    ROOT / "AGENTS.md",
]

CASE_WORDS = [
    "异兽迷城", "高阳", "阳阳", "高阳同学", "李薇薇", "薇薇", "黄琦", "黄警官",
    "青灵", "青翎", "青灵表哥", "王子凯", "小凯", "精神病人", "神经病男人",
    "班主任", "数学老师", "刘大爷", "胖子前台", "观光台女人", "李薇薇父母",
    "达万广场", "达万商城", "殡仪馆", "冰棺区", "高阳卧室", "教导处",
    "街心公园", "麻辣烫", "无摄像头小巷", "粉红酒店", "601房", "501房",
    "青扬大桥", "东桥头", "灵堂", "咖啡馆", "警局门口", "警察局",
    "三医院", "观景台", "沿江风光带", "河堤", "夜路", "唐刀", "匕首",
    "狙击枪", "M82A1", "铁盒", "纸条", "蓝药水", "特效药", "配枪",
    "身份证（王子凯）", "幸运系统", "痴兽", "迷失者", "人兽判别法",
    "序列号199", "别相信任何人", "绳索倒挂", "折叠监控", "轻轻一握拳",
    "四岁", "五岁", "SC_0002", "SC_0007", "爷爷", "奶奶", "爸爸", "父亲",
    "妈妈", "母亲", "妹妹", "老妹",
]

CASE_PATTERNS = [
    r"第\s*\d+\s*章才",
    r"\bSC_\d{4}\b",
    r"\bCH_\d{4}\b",
    r"\bT\d+\s*(?:仍|在|记|状态点)",
]


# Spec deltas of the layout change ride the same scan: syncing them into
# openspec/specs must persist no case material.
OPENSPEC_DELTA_DOCS = [
    ROOT / "openspec" / "changes" / "ndstg-autonomy-layout" / "specs" / "ndstg-atlas-panel" / "spec.md",
    ROOT / "openspec" / "changes" / "ndstg-autonomy-layout" / "specs" / "ndstg-mechanism" / "spec.md",
]
# One historical scenario title already lives in the main spec; OpenSpec forces it to
# be carried verbatim by MODIFIED deltas. The title line itself is exempt from the scan
# (its body is genericized); everything else must be clean.
HISTORICAL_TITLE = "Frame title names both chapters of SC_0012"

BROADER_PATTERNS = CASE_PATTERNS + [
    r"\bT\d+\b",
    r"第\s*\d+\s*章",
]


def test_workflow_docs_carry_no_case_material():
    import re  # noqa: PLC0415
    for f in WORKFLOW_DOCS + OPENSPEC_DELTA_DOCS:
        text = f.read_text(encoding="utf-8").replace(HISTORICAL_TITLE, "<historical>")
        for word in CASE_WORDS:
            assert word not in text, (f.name, word)
        for pat in BROADER_PATTERNS:
            assert not re.search(pat, text), (f.name, pat)


def test_workflow_docs_carry_no_shipped_name_or_alias(demo):
    """Data-derived scan (no hand list to drift): no canonical_name or alias from the
    shipped demo may appear in the workflow docs."""
    names = set()
    for e in demo.get("entities", []):
        if e.get("canonical_name"):
            names.add(e["canonical_name"])
        for a in e.get("aliases") or []:
            names.add(a)
    assert "异兽迷城" not in names  # sanity: names really parsed from the demo
    for f in WORKFLOW_DOCS:
        text = f.read_text(encoding="utf-8")
        for name in names:
            assert name not in text, (f.name, name)


def test_workflow_docs_carry_autonomy_procedures():
    docs = {f.name: f.read_text(encoding="utf-8") for f in WORKFLOW_DOCS}
    skill = docs["SKILL.md"]
    # fallback chain (data path + chapter directory), ask only when indistinguishable
    for key in ("参数兜底链", "会话最近", "仓库默认演示数据路径", "ndstg_project/",
                "同名书目目录", "project.source_chapters", "不可逆删除"):
        assert key in skill, key
    # candidate disposition + participant WARN procedure + completion standard
    flat = skill.replace("\n", "")
    for key in ("有原文行号支撑即落数据", "纯噪声", "点名", "三轮无进展",
                "不整体停摆", "以提问结尾", "changed_entities"):
        assert key in flat, key
    assert "从未出现" in flat and "移出参与者表" in flat
    # fallback chain ORDER: data path chain steps appear in the written order
    chain = skill.replace("\n", "")
    pos = [chain.index(k) for k in ("参数 > 会话最近", "仓库默认演示数据路径", "ndstg_project/")]
    assert pos == sorted(pos), pos
    chpos = [chain.index(k) for k in ("章节目录：参数", "原文根探测", "project.source_chapters")]
    assert chpos == sorted(chpos), chpos
    # no blocking wording anywhere: every bare 问人 occurrence must sit in a
    # negation/exception context ("不问人", "才问人", "不单独等用户裁决" style),
    # never as an instruction to ask first.
    scan_docs = dict(docs)
    scan_docs["AGENTS.md"] = docs["AGENTS.md"].split("## 小说图谱工程（NDSTG）", 1)[1]
    for name, text in scan_docs.items():
        flat = text.replace("\n", "")
        assert "人判" not in flat and "停下报告" not in flat and "停下并报告" not in flat
        assert "先问人要" not in flat and "先问人索要" not in flat
        for i in range(len(flat)):
            if flat.startswith("先问人", i):
                assert flat[max(0, i - 2):i].endswith("不"), flat[max(0, i - 6):i + 4]
        assert "等待用户确认" not in flat
        for i in range(len(flat)):
            if flat.startswith("等用户裁决", i):
                assert "不" in flat[max(0, i - 4):i], flat[max(0, i - 8):i + 6]
        for i in range(len(flat)):
            if flat.startswith("问人", i):
                ctx = flat[max(0, i - 12):i + 2]
                assert not ctx.startswith("先") and (
                    "不" in ctx[2:] or "不可逆删除时" in ctx or "无法区分时" in ctx), (name, ctx)
    for name in ("ndstg-deconstruct.md", "ndstg-fix.md", "ndstg-verify.md"):
        assert "兜底链" in docs[name], name
        assert "不以提问结尾" in docs[name], name
    # AGENTS.md autonomy sentences + NDSTG section length cap
    agents = docs["AGENTS.md"]
    assert "自主" in agents and "不可逆删除时" in agents
    section = agents.split("## 小说图谱工程（NDSTG）", 1)[1]
    assert len(section.strip().splitlines()) <= 35, len(section.strip().splitlines())


def test_workflow_files_exist_and_parse():
    from freehand import session  # noqa: PLC0415
    skill = ROOT / ".freehand" / "skills" / "ndstg" / "SKILL.md"
    assert skill.is_file()
    meta = session.front_matter(skill.read_text(encoding="utf-8"))
    assert meta.get("name") == "ndstg" and meta.get("description")
    for trigger in ("解构", "图谱", "NDSTG", "时空"):
        assert trigger in meta["description"]
    for name in ("ndstg-deconstruct", "ndstg-fix", "ndstg-verify"):
        f = ROOT / ".freehand" / "commands" / f"{name}.md"
        assert f.is_file(), name
        text = f.read_text(encoding="utf-8")
        assert session.front_matter(text).get("description"), name
        assert "$ARGUMENTS" in text, name


# --- shipped demo identity pins (review fix: deleting an entity must fail) ---

NEW_ENTITY_IDS = {
    "ENT_FAMILY_GRANDPA", "ENT_FAMILY_GRANDMA", "ENT_FAMILY_DAD", "ENT_FAMILY_MOM",
    "ENT_SISTER", "ENT_TEACHER", "ENT_LIUDAYE", "ENT_FATCLERK", "ENT_COUSIN",
    "ENT_LI_PARENTS", "ENT_LOOKOUT_WOMAN",
    "LOC_HALL", "LOC_CAFE", "LOC_POLICE_GATE", "LOC_HOSPITAL", "LOC_LOOKOUT", "LOC_ROOM601",
    "ITEM_TANGDAO", "ITEM_DAGGER", "ITEM_PISTOL", "ITEM_IRONBOX", "ITEM_SNIPER",
    "ITEM_PAPERSLIPS", "ITEM_DRUG", "ITEM_PHONE", "ITEM_WANG_ID",
    "RULE_LUCK_SYSTEM", "RULE_CHI_BEAST", "RULE_DISCRIMINATION",
}

def test_shipped_entity_identity_and_type_pins(demo):
    from collections import Counter
    ids = {e["entity_id"] for e in demo["entities"]}
    assert NEW_ENTITY_IDS <= ids
    assert ids - NEW_ENTITY_IDS == {
        "ENT_GAOYANG", "ENT_LIWEIWEI", "ENT_QINGLING", "ENT_HUANGQI", "ENT_WANGZIKAI",
        "ENT_PATIENT", "LOC_NIGHT_ROAD", "LOC_DAWAN_PLAZA", "LOC_FUNERAL_TEAROOM",
        "LOC_GAOYANG_BEDROOM", "LOC_CLASSROOM", "LOC_TEACHING_OFFICE", "LOC_PARK",
        "LOC_MALATANG_STALL", "LOC_GAOYANG_HOME", "LOC_ALLEY", "LOC_PINK_HOTEL",
        "LOC_QINGYANG_BRIDGE_EAST", "RULE_BEAST_AWARENESS", "RULE_TALENT_SEQUENCE"}
    assert Counter(e["entity_type"] for e in demo["entities"]) == {
        "character": 17, "location": 18, "item": 9, "faction_or_rule": 5}
    assert Counter(e["edge_category"] for e in demo["edges"]) == {
        "entity_interaction": 25, "spatial_topology": 8}
    # canonical names feed audit known-names: deleting teacher/cousin fails here.
    names = {e["canonical_name"] for e in demo["entities"]}
    assert {"班主任（数学老师）", "青灵表哥", "刘大爷", "胖子前台"} <= names

def test_shipped_key_state_ticks_and_edges(demo):
    by_id = {e["entity_id"]: e for e in demo["entities"]}
    def ticks(eid): return [s["tick"] for s in by_id[eid]["state_timeline"]]
    assert ticks("ENT_SISTER") == [1, 2, 6, 16]
    assert ticks("ENT_FAMILY_GRANDPA") == [1, 2, 16]
    assert ticks("ENT_COUSIN") == [20]
    assert ticks("ITEM_PHONE") == [2, 3, 6, 9, 19]
    assert ticks("RULE_LUCK_SYSTEM") == [5, 6, 16]
    assert ticks("RULE_CHI_BEAST") == [11, 14]
    assert ticks("RULE_DISCRIMINATION") == [6, 20]
    assert ticks("LOC_GAOYANG_HOME") == [1, 16]
    assert ticks("ENT_LI_PARENTS") == [10, 11]
    assert ticks("ENT_LOOKOUT_WOMAN") == [20]
    # holder transfers pinned
    phone = {s["tick"]: s for s in by_id["ITEM_PHONE"]["state_timeline"]}
    assert "王子凯" in phone[3]["change_summary"] and "偷" in phone[3]["change_summary"]
    assert "妹妹" in phone[6]["change_summary"]
    sniper = {s["tick"]: s for s in by_id["ITEM_SNIPER"]["state_timeline"]}
    assert "高阳背负" in sniper[18]["type_attrs"]["持有人"]
    edge = next(e for e in demo["edges"] if e["edge_id"] == "EDGE_INT_PATIENT_HUANG")
    assert edge["source_id"] == "ENT_PATIENT" and edge["target_id"] == "ENT_HUANGQI"
    assert edge["state_timeline"][0].get("retrospective") is True
    e14 = next(e for e in demo["edges"] if e["edge_id"] == "EDGE_INT_014")
    assert e14["target_id"] == "ENT_LOOKOUT_WOMAN"
    scenes = {s["scene_id"]: s for s in demo["scenes"]}
    for sid in ("SC_0002", "SC_0006", "SC_0007", "SC_0008", "SC_0012"):
        assert scenes[sid]["spatially_unified"] is False, sid
    assert "推测爷爷必为兽" in scenes["SC_0009"]["factual_summary"]
    assert "安全套" in scenes["SC_0012"]["factual_summary"]
    assert "17" in next(s for s in by_id["RULE_LUCK_SYSTEM"]["state_timeline"]
                        if s["tick"] == 16)["change_summary"]

def test_validate_new_checks_catch_regressions(demo):
    import copy as _copy
    p = _copy.deepcopy(demo)
    # anchor: reference a location before its first state
    home = next(e for e in p["entities"] if e["entity_id"] == "LOC_GAOYANG_HOME")
    home["state_timeline"] = [s for s in home["state_timeline"] if s["tick"] != 1]
    home["lifespan_ticks"] = [16, 16]
    _assert_fail(p, "NDSTG_LOCATION_ANCHOR")
    # canvas overlap: move two locations together
    p2 = _copy.deepcopy(demo)
    locs = [e for e in p2["entities"] if e["entity_type"] == "location"][:2]
    locs[1]["viz_base"]["canvas_pos"] = dict(locs[0]["viz_base"]["canvas_pos"])
    assert _issues(p2, "NDSTG_CANVAS_OVERLAP")
    # edge endpoint: drop retrospective from patient edge
    p3 = _copy.deepcopy(demo)
    pe = next(e for e in p3["edges"] if e["edge_id"] == "EDGE_INT_PATIENT_HUANG")
    pe["state_timeline"][0].pop("retrospective", None)
    _assert_fail(p3, "NDSTG_EDGE_ENDPOINT")

def test_eval_carried_status_flagged(demo):
    at10 = ndstg.eval_slice(demo, 10)
    by = {r["entity_id"]: r for r in at10["entities"]}
    assert by["ENT_FAMILY_GRANDPA"]["status"] == "carried"
    assert by["ENT_GAOYANG"]["status"] == "active"
    assert by["ENT_LIWEIWEI"]["status"] == "faded"


def test_audit_long_candidate_not_suppressed_by_containment_and_suppressed_logged(tmp_path):
    # 3-char candidate 王小明 must NOT vanish because known 黄警官/小明... contains a
    # syllable; only exact known-prefix fragments are suppressed and logged.
    text = ("王小明来了，王小明走了，王小明又来了。\n"
            "高阳说了一遍，高阳说两遍，高阳说三遍。\n")
    d = tmp_path / "ch"
    d.mkdir()
    (d / "chapter1_content.txt").write_text(text, encoding="utf-8")
    project = {"entities": [{"entity_id": "E1", "canonical_name": "高阳", "aliases": []}]}
    result = ndstg.audit_candidates(project, d, 1, 1)
    names = {c["name"] for c in result["person_candidates"]}
    assert "王小明" in names
    suppressed = {c["name"]: c["reason"] for c in result["person_candidates_suppressed"]}
    assert suppressed.get("高阳说") == "known-prefix-fragment"
