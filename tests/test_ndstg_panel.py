"""NDSTG spacetime panel: shipped demo data integrity + pure slicing helpers + static serving.

Offline only: the demo project is read from `src/freehand/web/ndstg-data.js` (the file the
browser loads) and the pure helpers are exercised against it in Node when available, else
reimplemented assertions over the parsed payload. No model API is called.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from freehand import server

WEB = Path(server.__file__).parent / "web"
DATA_JS = WEB / "ndstg-data.js"


def load_demo() -> dict:
    """Parse the shipped demo payload (it is JSON assigned to a window global)."""
    text = DATA_JS.read_text(encoding="utf-8")
    payload = text.split("window.freehandNdstgDemo = ", 1)[1].rstrip().rstrip(";")
    # The file wraps long strings with JS `+` concatenation; collapse via JSON-safe join:
    # strip the concat operators outside strings by evaluating the literal pieces.
    payload = re.sub(r'"\s*\+\s*\n\s*"', "", payload)
    payload = re.sub(r'"\s*\+\s*"', "", payload)
    return json.loads(payload)


@pytest.fixture(scope="module")
def demo() -> dict:
    return load_demo()


def test_demo_project_shape_and_provenance(demo):
    assert demo["project"]["source_chapters"] == [1, 10]
    assert "第1-10章" in demo["project"]["label_zh"]
    assert len(demo["chapters"]) == 10
    assert len(demo["scenes"]) == 12
    assert len(demo["ticks"]) == 20
    assert [t["tick"] for t in demo["ticks"]] == list(range(1, 21))
    types = {e["entity_type"] for e in demo["entities"]}
    assert types == {"character", "location", "faction_or_rule"}
    cats = {e["edge_category"] for e in demo["edges"]}
    assert cats == {"spatial_topology", "entity_interaction"}


def test_demo_referential_integrity(demo):
    ids = {e["entity_id"] for e in demo["entities"]}
    scenes = {s["scene_id"]: s for s in demo["scenes"]}
    for edge in demo["edges"]:
        assert edge["source_id"] in ids and edge["target_id"] in ids, edge["edge_id"]
        assert edge["viz_edge"]["color"] and "width" in edge["viz_edge"]
    for scene in demo["scenes"]:
        assert scene["primary_location_id"] in ids, scene["scene_id"]
        assert set(scene["participant_ids"]) <= ids, scene["scene_id"]
        assert scene["narrative_time"]["expression"]
        # scene tick_range matches the ticks assigned to it
        assigned = [t["tick"] for t in demo["ticks"] if t["scene_id"] == scene["scene_id"]]
        assert assigned and min(assigned) == scene["tick_range"][0] \
            and max(assigned) == scene["tick_range"][1], scene["scene_id"]
    for chapter in demo["chapters"]:
        assert set(chapter["scene_ids"]) <= set(scenes), chapter["chapter_id"]
    for entity in demo["entities"]:
        for state in entity["state_timeline"]:
            assert entity["lifespan_ticks"][0] <= state["tick"] <= entity["lifespan_ticks"][1], entity["entity_id"]
            assert state["scene_id"] in scenes, entity["entity_id"]
            if "location_id" in state:
                assert state["location_id"] in ids, entity["entity_id"]


def _state_at(entity: dict, tick: int):
    if tick < entity["lifespan_ticks"][0]:
        return None
    best = None
    for st in entity["state_timeline"]:
        if st["tick"] <= tick and (best is None or st["tick"] > best["tick"]):
            best = st
    return best


def test_state_at_and_lifespan_filter(demo):
    by_id = {e["entity_id"]: e for e in demo["entities"]}
    gaoyang = by_id["ENT_GAOYANG"]
    assert _state_at(gaoyang, 1)["viz_state"]["status_tag"] == "普通人"
    assert _state_at(gaoyang, 2)["tick"] == 1                      # carries forward
    assert _state_at(gaoyang, 5)["viz_state"]["status_tag"] == "觉醒者"
    assert _state_at(gaoyang, 5)["custom_attrs"]["luck_points"] == 3
    assert _state_at(gaoyang, 16)["custom_attrs"]["luck_points"] == 30
    liweiwei = by_id["ENT_LIWEIVI"]
    assert _state_at(liweiwei, 2) is None                          # not yet appeared
    assert _state_at(liweiwei, 4)["viz_state"]["status_tag"] == "嗔兽显形"
    assert liweiwei["lifespan_ticks"] == [3, 5]                    # dies at tick 5


def test_visible_slice_counts(demo):
    def visible(tick):
        nodes = [e for e in demo["entities"] if _state_at(e, tick) is not None]
        edges = []
        for edge in demo["edges"]:
            states = [s for s in edge["state_timeline"] if s["tick"] <= tick]
            if states and edge["source_id"] in {e["entity_id"] for e in nodes} \
                    and edge["target_id"] in {e["entity_id"] for e in nodes}:
                edges.append(edge)
        return nodes, edges

    nodes1, edges1 = visible(1)
    assert {e["entity_id"] for e in nodes1} == {"ENT_GAOYANG", "ENT_PATIENT", "LOC_NIGHT_ROAD"}
    assert edges1 == []
    nodes6, _ = visible(6)
    faded = [e["entity_id"] for e in nodes6 if 6 > e["lifespan_ticks"][1]]
    assert faded == ["ENT_LIWEIVI", "ENT_PATIENT", "LOC_NIGHT_ROAD", "LOC_DAWAN_PLAZA"]
    nodes10, edges10 = visible(10)
    assert "EDGE_INT_005" in {e["edge_id"] for e in edges10}
    assert "EDGE_SPATIAL_001" in {e["edge_id"] for e in edges10}


def test_scene_slice_and_bridge_order(demo):
    scene6 = next(s for s in demo["scenes"] if s["scene_id"] == "SC_0006")
    assert scene6["tick_range"] == [10, 11]
    assert scene6["primary_location_id"] == "LOC_FUNERAL_TEAROOM"
    by_id = {e["entity_id"]: e for e in demo["entities"]}
    tearoom_x = by_id["LOC_FUNERAL_TEAROOM"]["viz_base"]["canvas_pos"]["x"]
    bridge_x = by_id["LOC_QINGYANG_BRIDGE_EAST"]["viz_base"]["canvas_pos"]["x"]
    assert bridge_x > tearoom_x


def test_deterministic_fallback_layout(demo):
    def layout(entities):
        pos, missing = {}, []
        for e in entities:
            q = e.get("viz_base", {}).get("canvas_pos")
            if q:
                pos[e["entity_id"]] = (24 + q["x"] * 592, 24 + q["y"] * 352)
            else:
                missing.append(e)
        import math
        cols = max(1, math.ceil(math.sqrt(len(missing) or 1)))
        rows = max(1, math.ceil(len(missing) / cols))
        for i, e in enumerate(missing):
            pos[e["entity_id"]] = (640 * ((i % cols) + 0.5) / cols, 400 * (math.floor(i / cols) + 0.5) / rows)
        return pos

    stripped = [dict(e, viz_base={}) for e in demo["entities"]]
    assert layout(stripped) == layout(stripped)                    # same input, same output
    assert len(set(layout(stripped).values())) == len(stripped)   # no collisions


def test_js_helpers_agree_with_python_when_node_available(demo, tmp_path):
    node = shutil.which("node")
    if not node:
        pytest.skip("node not available for JS helper cross-check")
    script = tmp_path / "check.js"
    script.write_text(
        "global.window = {};\n"
        f"require({json.dumps(str(DATA_JS))});\n"
        "const d = window.freehandNdstgDemo;\n"
        "function stateAt(e, t){ if(!e||t<e.lifespan_ticks[0]) return null; let b=null;"
        " for(const s of e.state_timeline) if(s.tick<=t&&(!b||s.tick>b.tick)) b=s; return b; }\n"
        "const g = d.entities.find(e=>e.entity_id==='ENT_GAOYANG');\n"
        "const out = {t1: stateAt(g,1)?.viz_state?.status_tag, t2tick: stateAt(g,2)?.tick,"
        " t5: stateAt(g,5)?.viz_state?.status_tag, t16luck: stateAt(g,16)?.custom_attrs?.luck_points,"
        " liBefore: stateAt(d.entities.find(e=>e.entity_id==='ENT_LIWEIVI'),2)};\n"
        "console.log(JSON.stringify(out));\n", encoding="utf-8")
    proc = subprocess.run([node, str(script)], capture_output=True, text=True, timeout=30)
    assert proc.returncode == 0, proc.stderr
    got = json.loads(proc.stdout.strip().splitlines()[-1])
    assert got == {"t1": "普通人", "t2tick": 1, "t5": "觉醒者", "t16luck": 30, "liBefore": None}


class _StaticServer:
    def __init__(self, cwd):
        self.httpd, self.hub = server.make_server(cwd)
        self.base = f"http://127.0.0.1:{self.httpd.server_address[1]}"
        threading.Thread(target=self.httpd.serve_forever, daemon=True).start()

    def get(self, path):
        req = urllib.request.Request(self.base + path)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.status, resp.headers.get_content_type(), resp.read()
        except urllib.error.HTTPError as exc:
            return exc.code, "", exc.read()

    def close(self):
        self.httpd.shutdown()
        self.httpd.server_close()


def test_demo_data_file_is_served_as_static_js(tmp_path, monkeypatch):
    srv = _StaticServer(tmp_path / "cwd")
    try:
        status, ctype, body = srv.get("/ndstg-data.js")
        assert status == 200 and ctype == "text/javascript"
        assert "演示数据" in body.decode("utf-8")
        assert b"freehandNdstgDemo" in body
        assert b"LOC_QINGYANG_BRIDGE_EAST" in body
        assert srv.get("/ndstg-data.json")[0] == 403           # no json route exists
    finally:
        srv.close()


def test_demo_data_dev_edit_flips_reload_stamp(tmp_path, monkeypatch):
    web = tmp_path / "web"
    web.mkdir()
    for p in WEB.iterdir():
        if p.is_file() and p.suffix in server.TYPES:
            shutil.copyfile(p, web / p.name)
    monkeypatch.setattr(server, "DEV", True)
    monkeypatch.setattr(server, "DEV_WEB", web)
    srv = _StaticServer(tmp_path / "cwd2")
    try:
        def stamp():
            req = urllib.request.Request(srv.base + "/api/dev/reload",
                                         headers={"Authorization": f"Bearer {srv.hub.token}"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                return json.loads(resp.read())["version"]

        before = stamp()
        (web / "ndstg-data.js").write_text((web / "ndstg-data.js").read_text() + "\n// edit\n")
        assert stamp() != before
        status, _, body = srv.get("/ndstg-data.js")
        assert status == 200 and body.endswith(b"// edit\n")
    finally:
        srv.close()
