"""NDSTG spacetime panel: shipped demo data integrity + shipped pure helpers + static serving.

Offline only. The demo payload is read from `src/freehand/web/ndstg-data.js`, and every
slicing assertion calls the *shipped* helpers (`window.freehandWorkbench.ndstgStateAt`
etc.) by loading `workbench.js` in Node — never a Python reimplementation. Node is
required: without it these tests fail loudly rather than pass vacuously. No model API.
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
WORKBENCH_JS = WEB / "workbench.js"


def load_demo() -> dict:
    """Parse the shipped demo payload (JSON assigned to a window global, long strings
    joined by JS `+` concatenation which the loader collapses)."""
    text = DATA_JS.read_text(encoding="utf-8")
    payload = text.split("window.freehandNdstgDemo = ", 1)[1].rstrip().rstrip(";")
    payload = re.sub(r'"\s*\+\s*\n\s*"', "", payload)
    payload = re.sub(r'"\s*\+\s*"', "", payload)
    return json.loads(payload)


@pytest.fixture(scope="module")
def demo() -> dict:
    return load_demo()


def _node() -> str:
    node = shutil.which("node")
    assert node, "node is required to exercise the shipped JS helpers (install Node.js)"
    return node


def run_helpers(tmp_path: Path, body: str) -> dict:
    """Load ndstg-data.js + workbench.js in Node and evaluate `body` (returns JSON)."""
    script = tmp_path / "helpers-check.js"
    script.write_text(
        "global.window = {};\n"
        # workbench.js is an IIFE over browser globals (state.js provides recall/el/$/icon…);
        # stub only what it touches at load so the shipped helpers run for real.
        "const fakeEl = () => ({style: {}, classList: {add(){}, toggle(){}, contains: () => false},"
        " append(){}, appendChild(){}, prepend(){}, setAttribute(){}, addEventListener(){}, focus(){},"
        " querySelector: () => null, querySelectorAll: () => [], closest: () => null, remove(){},"
        " dataset: {}, textContent: '', hidden: false, isConnected: true, tabIndex: 0});\n"
        "global.document = {documentElement: {lang: 'en', style: {}}, body: fakeEl(),"
        " querySelector: () => null, querySelectorAll: () => [], getElementById: () => fakeEl(),"
        " createElement: fakeEl, createElementNS: fakeEl, addEventListener() {},"
        " removeEventListener() {}, hidden: false, createTextNode: (t) => ({textContent: t})};\n"
        "global.window.document = global.document;\n"
        "global.addEventListener = () => {};\nglobal.location = {reload() {}};\n"
        "global.localStorage = {getItem: () => null, setItem() {}};\n"
        "global.sessionStorage = global.localStorage;\nglobal.navigator = {userAgent: 'node-test'};\n"
        "global.innerWidth = 1200; global.innerHeight = 800;\n"
        # helpers shared with app.js/state.js in the browser, stubbed for load only
        "global.recall = (_k, dflt) => dflt; global.keep = () => {}; global.guard = (f) => f;\n"
        "global.el = fakeEl; global.$ = () => fakeEl(); global.icon = () => fakeEl();\n"
        "global.MOD = 'Ctrl'; global.desktop = null; global.toast = () => {};\n"
        "global.activityGlyph = () => fakeEl(); global.panelEmpty = () => fakeEl();\n"
        "global.applyAppearance = () => {};\n"
        "global.matchMedia = () => ({matches: false, addEventListener() {}});\n"
        "global.ResizeObserver = class {observe() {} disconnect() {}};\n"
        "global.MutationObserver = class {observe() {} disconnect() {}};\n"
        "global.requestAnimationFrame = (f) => 0; global.cancelAnimationFrame = () => {};\n"
        "global.EventSource = class {}; global.WebSocket = class {};\n"
        "global.active = () => true;\n"
        f"require({json.dumps(str(DATA_JS))});\n"
        "try { require(" + json.dumps(str(WORKBENCH_JS)) + "); } catch (e) { console.error('load:', e.message); }\n"
        "const W = window.freehandWorkbench, d = window.freehandNdstgDemo;\n"
        "if (!W || !W.ndstgStateAt) { console.error('helpers missing'); process.exit(2); }\n"
        + body + "\n", encoding="utf-8")
    proc = subprocess.run([_node(), str(script)], capture_output=True, text=True, timeout=60)
    assert proc.returncode == 0, proc.stderr
    return json.loads(proc.stdout.strip().splitlines()[-1])


def test_demo_project_shape_and_provenance(demo):
    assert demo["project"]["source_chapters"] == [1, 10]
    assert demo["project"]["label_zh"] == "演示数据：《异兽迷城》第1-10章原文解构，按 NDSTG v4.0 Schema"
    assert len(demo["chapters"]) == 10
    assert len(demo["scenes"]) == 12
    assert len(demo["ticks"]) == 20
    assert [t["tick"] for t in demo["ticks"]] == list(range(1, 21))
    types = {e["entity_type"] for e in demo["entities"]}
    assert types == {"character", "location", "faction_or_rule", "item"}
    cats = {e["edge_category"] for e in demo["edges"]}
    assert cats == {"spatial_topology", "entity_interaction"}


def test_demo_referential_integrity(demo):
    ids = {e["entity_id"] for e in demo["entities"]}
    assert "ENT_LIWEIWEI" in ids and "ENT_LIWEIVI" not in ids
    scenes = {s["scene_id"]: s for s in demo["scenes"]}
    for edge in demo["edges"]:
        assert edge["source_id"] in ids and edge["target_id"] in ids, edge["edge_id"]
        assert edge["viz_edge"]["color"] and "width" in edge["viz_edge"]
    for scene in demo["scenes"]:
        assert scene["primary_location_id"] in ids, scene["scene_id"]
        assert set(scene["participant_ids"]) <= ids, scene["scene_id"]
        assert scene["narrative_time"]["expression"]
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


def test_tick_state_correspondence_both_ways(demo):
    """Every tick's changed_* claims have state points, and every state point is claimed."""
    states = {(s["tick"], e["entity_id"]) for e in demo["entities"] for s in e["state_timeline"]}
    edge_states = {(s["tick"], e["edge_id"]) for e in demo["edges"] for s in e["state_timeline"]}
    for tick in demo["ticks"]:
        for entity_id in tick["changed_entities"]:
            assert (tick["tick"], entity_id) in states, (tick["tick"], entity_id)
        for edge_id in tick["changed_edges"]:
            assert (tick["tick"], edge_id) in edge_states, (tick["tick"], edge_id)
    claimed_e = {(t["tick"], eid) for t in demo["ticks"] for eid in t["changed_entities"]}
    claimed_g = {(t["tick"], eid) for t in demo["ticks"] for eid in t["changed_edges"]}
    assert states == claimed_e
    assert edge_states == claimed_g


def test_chapter_ranges_aggregate_scenes(demo):
    for chapter in demo["chapters"]:
        ranges = [s["tick_range"] for s in demo["scenes"] if s["scene_id"] in chapter["scene_ids"]]
        assert chapter["tick_range"] == [min(r[0] for r in ranges), max(r[1] for r in ranges)], chapter["chapter_id"]


def test_lifespan_end_equals_last_state(demo):
    for entity in demo["entities"]:
        assert entity["lifespan_ticks"][1] == max(s["tick"] for s in entity["state_timeline"]), entity["entity_id"]


def test_shipped_helpers_state_at_and_visibility(tmp_path):
    got = run_helpers(tmp_path, """
      const byId = (id) => d.entities.find((e) => e.entity_id === id);
      const g = byId('ENT_GAOYANG'), li = byId('ENT_LIWEIWEI');
      const v1 = W.ndstgVisible(d, 1), v10 = W.ndstgVisible(d, 10), v20 = W.ndstgVisible(d, 20);
      const e5 = d.edges.find((e) => e.edge_id === 'EDGE_INT_005');
      console.log(JSON.stringify({
        g1: W.ndstgStateAt(g, 1)?.viz_state?.status_tag,
        g2tick: W.ndstgStateAt(g, 2)?.tick,
        g5luck: W.ndstgStateAt(g, 5)?.custom_attrs?.luck_points,
        g16luck: W.ndstgStateAt(g, 16)?.custom_attrs?.luck_points,
        liBefore: W.ndstgStateAt(li, 2),
        liAt5: W.ndstgStateAt(li, 5)?.viz_state?.status_tag,
        liFaded20: v20.byId.get('ENT_LIWEIWEI')?.faded,
        v1nodes: v1.nodes.map((n) => n.entity.entity_id).sort(),
        v10nonfaded: v10.edges.filter((e) => !e.faded).map((e) => e.edge.edge_id).sort(),
        v10faded: v10.edges.filter((e) => e.faded).map((e) => e.edge.edge_id).sort(),
        e5at10: W.ndstgEdgeAt(e5, 10)?.relation_type,
        e5at9: W.ndstgEdgeAt(e5, 9),
        sceneAt10: W.ndstgSceneAt(d, 10)?.scene_id,
        validRange: [W.ndstgValidRange([10, 11]), W.ndstgValidRange([11, 10]),
          W.ndstgValidRange(null), W.ndstgValidRange([1])],
      }));""")
    assert got["g1"] == "普通人"
    assert got["g2tick"] == 2                       # 高阳 has an explicit tick-2 dream state
    assert got["g5luck"] == 3 and got["g16luck"] == 30
    assert got["liBefore"] is None                  # not yet appeared
    assert got["liAt5"] == "已死亡"                  # death state at tick 5
    assert got["liFaded20"] is True
    assert got["v1nodes"] == ["ENT_FAMILY_DAD", "ENT_FAMILY_GRANDMA", "ENT_FAMILY_GRANDPA",
                            "ENT_FAMILY_MOM", "ENT_GAOYANG", "ENT_PATIENT", "ENT_SISTER",
                            "ITEM_PISTOL", "LOC_GAOYANG_HOME", "LOC_NIGHT_ROAD"]
    assert got["v10nonfaded"] == ["EDGE_INT_003", "EDGE_INT_004", "EDGE_INT_005", "EDGE_INT_007",
                                "EDGE_INT_TEACHER_LIPARENTS", "EDGE_KIN_GRANDMA",
                                "EDGE_KIN_GRANDPA", "EDGE_KIN_SISTER", "EDGE_SPATIAL_003"]
    assert got["v10faded"] == ["EDGE_INT_001", "EDGE_INT_002", "EDGE_SPATIAL_001"]
    assert got["e5at10"] == "摊牌告知" and got["e5at9"] is None
    assert got["sceneAt10"] == "SC_0006"
    assert got["validRange"] == [True, False, False, False]


def test_shipped_layout_honours_canvas_and_clamps(tmp_path):
    got = run_helpers(tmp_path, """
      const mk = (id, x, y) => ({entity_id: id, viz_base: {canvas_pos: {x, y}}});
      const fwd = W.ndstgLayout([mk('B', 0.9, 0.5), mk('A', 0.1, 0.5), {entity_id: 'C', viz_base: {}}]);
      const rev = W.ndstgLayout([{entity_id: 'C', viz_base: {}}, mk('A', 0.1, 0.5), mk('B', 0.9, 0.5)]);
      const clamped = W.ndstgLayout([mk('X', 2, -1)]);
      const again = W.ndstgLayout([mk('B', 0.9, 0.5), mk('A', 0.1, 0.5), {entity_id: 'C', viz_base: {}}]);
      console.log(JSON.stringify({
        bFwd: fwd.get('B'), aRev: rev.get('A'), bRev: rev.get('B'),
        sameTwice: JSON.stringify(fwd.get('B')) === JSON.stringify(again.get('B')),
        clamped: clamped.get('X'),
        bridgeRight: (() => { const p = W.ndstgLayout(d.entities);
          return p.get('LOC_QINGYANG_BRIDGE_EAST').x > p.get('LOC_FUNERAL_TEAROOM').x; })(),
      }));""")
    assert got["sameTwice"] is True
    assert got["bFwd"] == got["bRev"]               # declaration order cannot move recorded nodes
    assert got["bFwd"]["x"] > 550                   # 0.9 → near the right edge of the 640 viewBox
    assert got["aRev"]["x"] < 100
    assert got["clamped"] == {"x": 616, "y": 24}    # out-of-range canvas_pos clamps to [0,1]
    assert got["bridgeRight"] is True


def test_shipped_cluster_layout_migrates_and_persists(tmp_path):
    got = run_helpers(tmp_path, """
      const L1 = W.ndstgClusterLayout(d, 1), L3 = W.ndstgClusterLayout(d, 3),
        L10 = W.ndstgClusterLayout(d, 10), L20 = W.ndstgClusterLayout(d, 20);
      const near = (L, a, b) => Math.hypot(L.get(a).x - L.get(b).x, L.get(a).y - L.get(b).y);
      const box10 = W.ndstgFocusBox(d, 10, L10), box20 = W.ndstgFocusBox(d, 20, L20);
      const again = W.ndstgClusterLayout(d, 10);
      console.log(JSON.stringify({
        gy1: L1.get('ENT_GAOYANG')?.anchorId, gy3: L3.get('ENT_GAOYANG')?.anchorId,
        gy20: L20.get('ENT_GAOYANG')?.anchorId,
        nightAt20: L20.has('LOC_NIGHT_ROAD'), nightAt1: L1.has('LOC_DAWAN_PLAZA'),
        liAt3: L3.get('ENT_LIWEIWEI')?.anchorId,
        gyNearNight1: near(L1, 'ENT_GAOYANG', 'LOC_NIGHT_ROAD') < 160,
        gyNearDawan3: near(L3, 'ENT_GAOYANG', 'LOC_DAWAN_PLAZA') < 160,
        deterministic: JSON.stringify([...L10]) === JSON.stringify([...again]),
        box10scene: box10?.scene.scene_id, box10hasAnchor: box10?.members.includes('LOC_FUNERAL_TEAROOM'),
        box10hasGao: box10?.members.includes('ENT_GAOYANG'),
        box10prog: box10?.progress, box20prog: box20?.progress,
        allInWorld: [...L20.values()].every((p) => p.x >= 0 && p.x <= 880 && p.y >= 0 && p.y <= 560),
      }));""")
    assert got["gy1"] == "LOC_NIGHT_ROAD"        # tick-1 state location
    assert got["gy3"] == "LOC_DAWAN_PLAZA"       # migrated by tick 3
    assert got["gy20"] == "LOC_PINK_HOTEL"
    assert got["nightAt20"] is True              # anchors persist forever once appeared
    assert got["nightAt1"] is False              # but not before first appearance
    assert got["liAt3"] == "LOC_DAWAN_PLAZA"
    assert got["gyNearNight1"] is True and got["gyNearDawan3"] is True   # node followed its anchor
    assert got["deterministic"] is True
    assert got["box10scene"] == "SC_0006" and got["box10hasAnchor"] is True and got["box10hasGao"] is True
    assert got["box10prog"] == 0 and got["box20prog"] == 1
    assert got["allInWorld"] is True


def test_shipped_focus_box_contains_members_and_progress(tmp_path):
    got = run_helpers(tmp_path, """
      const boxAt = (tick) => W.ndstgFocusBox(d, tick, W.ndstgClusterLayout(d, tick));
      const inside = (box, tick, id) => {
        const p = W.ndstgClusterLayout(d, tick).get(id);
        const e = d.entities.find((x) => x.entity_id === id);
        const hw = e.entity_type === 'location' ? 92 : e.entity_type === 'character' ? 76 : 24;
        const hh = e.entity_type === 'location' ? 34 : e.entity_type === 'character' ? 24 : 28;
        return p.x - hw >= box.x - 1 && p.x + hw <= box.x + box.w + 1
          && p.y - hh >= box.y - 1 && p.y + hh <= box.y + box.h + 1;
      };
      const b10 = boxAt(10), b11 = boxAt(11), b3 = boxAt(3), b4 = boxAt(4);
      const single = (() => {
        const mk = (id, tr, type, loc) => ({entity_id: id, entity_type: type,
          lifespan_ticks: [1, 99], viz_base: {canvas_pos: {x: 0.5, y: 0.5}},
          state_timeline: [{tick: 1, scene_id: 'S1', location_id: loc,
            viz_state: {color: '#123456'}}]});
        const proj = {entities: [mk('L1', 1, 'location', 'L1'),
            mk('C1', 1, 'character', 'L1')],
          scenes: [{scene_id: 'S1', tick_range: [1, 1], primary_location_id: 'L1',
            participant_ids: ['C1']}],
          chapters: [{chapter_id: 'CH_0001', scene_ids: ['S1']}], edges: []};
        return W.ndstgFocusBox(proj, 1, W.ndstgClusterLayout(proj, 1));
      })();
      console.log(JSON.stringify({
        b10all: b10.members.every((id) => inside(b10, 10, id)),
        b11all: b11.members.every((id) => inside(b11, 11, id)),
        b10prog: b10.progress, b11prog: b11.progress,
        b3prog: b3.progress, b4prog: b4.progress,
        singleProg: single?.progress, singleScene: single?.scene.scene_id,
        noScene: W.ndstgFocusBox(d, 99, W.ndstgClusterLayout(d, 99)),
        b20chapter: boxAt(20)?.chapter?.chapter_id,
        b20chapters: (boxAt(20)?.chapters || []).map((c) => c.chapter_id),
      }));""")
    assert got["b10all"] is True and got["b11all"] is True   # every member p±(hw,hh) inside the box
    assert got["b10prog"] == 0 and got["b11prog"] == 1       # SC_0006 ticks 10-11 (span 1)
    assert abs(got["b3prog"] - 0) < 1e-9 and abs(got["b4prog"] - 0.5) < 1e-9  # SC_0002 ticks 3-5 mid = 0.5
    assert got["singleProg"] == 1                            # span===0 branch: complete
    assert got["singleScene"] == "S1"
    assert got["noScene"] is None
    assert got["b20chapters"] == ["CH_0009", "CH_0010"]      # all source chapters, not only the first
    assert got["b20chapter"] == "CH_0009"                    # first chapter kept for old callers


def test_shipped_scene_chapters_helper(tmp_path):
    """ndstgSceneChapters: source_chapters wins, scene_ids is the fallback; labels + unity.

    Runs twice: en (default stub lang) and zh-CN (documentElement.lang flipped before
    the second pass, so every tr() branch actually executes in both languages).
    """
    body_en = """
      const sceneOf = (id) => d.scenes.find((s) => s.scene_id === id);
      const ids = (cs) => cs.map((c) => c.chapter_id);
      const nosrc = {scene_id: 'SC_0008'};                       // no source_chapters -> scene_ids fallback
      const empty = {scene_id: 'SC_9999', source_chapters: []}; // neither source nor membership
      const unknown = {scene_id: 'SC_X', source_chapters: [99]}; // number with no chapter object
      const mixed = {scene_id: 'SC_Y', source_chapters: [3, 2]}; // unsorted input must sort
      const dupUnknown = {scene_id: 'SC_Z', source_chapters: [5, 99, 5, 6]};
      const emptyInPartition = {scene_id: 'SC_0007', source_chapters: []}; // in CH_0006/0007 partition
      const chA = {chapter_id: 'CH_A', title: 'Foo'};
      const ch5Override = {chapter_id: 'CH_9999', source_chapter: 5, title: '身份暴露'};
      const chs12 = W.ndstgSceneChapters(d, sceneOf('SC_0012'));
      const chs6 = W.ndstgSceneChapters(d, sceneOf('SC_0006'));
      const chs3 = W.ndstgSceneChapters(d, sceneOf('SC_0003'));
      const chs1 = W.ndstgSceneChapters(d, sceneOf('SC_0001'));
      const noncontig = W.ndstgSceneChapters(d, {scene_id: 'Z', source_chapters: [2, 4]});
      const unityOf = (o) => W.ndstgSpacetimeLabel(o);
      console.log(JSON.stringify({
        sc12: ids(chs12), sc6: ids(chs6), sc3: ids(chs3), sc1: ids(chs1),
        fallback: ids(W.ndstgSceneChapters(d, nosrc)),
        emptyInPartition: ids(W.ndstgSceneChapters(d, emptyInPartition)),
        empty: ids(W.ndstgSceneChapters(d, empty)),
        unknown: ids(W.ndstgSceneChapters(d, unknown)),
        dupUnknown: ids(W.ndstgSceneChapters(d, dupUnknown)),
        mixed: ids(W.ndstgSceneChapters(d, mixed)),
        nullScene: W.ndstgSceneChapters(d, null),
        nullProject: W.ndstgSceneChapters(null, sceneOf('SC_0001')),
        label12full: W.ndstgChapterLabel(chs12), label12short: W.ndstgChapterLabel(chs12, false),
        label6full: W.ndstgChapterLabel(chs6), label1full: W.ndstgChapterLabel(chs1),
        label3full: W.ndstgChapterLabel(chs3),
        labelUnsorted: W.ndstgChapterLabel([chs12[1], chs12[0]]),
        labelEmpty: W.ndstgChapterLabel([]),
        labelNullList: W.ndstgChapterLabel(null),
        labelNonContig: W.ndstgChapterLabel(noncontig, false),
        labelNonContigFull: W.ndstgChapterLabel(noncontig),
        labelNoTitle: W.ndstgChapterLabel([{chapter_id: 'CH_0007'}]),
        labelCHA: W.ndstgChapterLabel([chA]),
        labelCHAshort: W.ndstgChapterLabel([chA], false),
        labelOverride: W.ndstgChapterLabel([ch5Override]),
        labelNullEntry: W.ndstgChapterLabel([null, chs1[0]]),
        labelNumTitle: W.ndstgChapterLabel([{chapter_id: 'CH_0001', title: 42}]),
        unityTT: unityOf({spatially_unified: true, temporally_continuous: true}),
        unityFT: unityOf({spatially_unified: false, temporally_continuous: true}),
        unityTF: unityOf({spatially_unified: true, temporally_continuous: false}),
        unityFF: unityOf({spatially_unified: false, temporally_continuous: false}),
        unityMissing: unityOf({}),
        unityNull: unityOf(null),
        unitySuOnly: unityOf({spatially_unified: true}),
        unityTcOnly: unityOf({temporally_continuous: false}),
        unityNonBool1: unityOf({spatially_unified: 1, temporally_continuous: "yes"}),
        unityNonBool0: unityOf({spatially_unified: 0, temporally_continuous: null}),
        unitySC1: unityOf(sceneOf('SC_0001')),
        unitySC2: unityOf(sceneOf('SC_0002')),
        // malformed types must never throw (crashes whole panel today)
        srcString: ids(W.ndstgSceneChapters(d, {scene_id: 'SC_0001', source_chapters: '1'})),
        srcNumber: ids(W.ndstgSceneChapters(d, {scene_id: 'SC_0001', source_chapters: 1})),
        srcObject: ids(W.ndstgSceneChapters(d, {scene_id: 'SC_0001', source_chapters: {0: 1}})),
        srcNullEntries: ids(W.ndstgSceneChapters(d, {scene_id: 'SC_0001',
          source_chapters: [null, undefined, 1]})),
        chapterNullEntries: ids(W.ndstgSceneChapters(
          {chapters: [null, undefined, ...d.chapters]}, sceneOf('SC_0001'))),
        chapterStringIds: ids(W.ndstgSceneChapters(
          {chapters: [{chapter_id: 'CH_0001', scene_ids: 'SC_0001'}]},
          {scene_id: 'SC_0001'})),
        chaptersUnsorted: ids(W.ndstgSceneChapters(
          {chapters: [...d.chapters].reverse()}, sceneOf('SC_0012'))),
        noThrow: (() => { try {
          W.ndstgChapterLabel([null, {}, {title: 7}]);
          W.ndstgSpacetimeLabel({spatially_unified: {}, temporally_continuous: []});
          W.ndstgSceneChapters({chapters: 'nope'}, {scene_id: 'S', source_chapters: [1]});
          W.ndstgSceneChapters(d, {scene_id: 'S', source_chapters: [{}]});
          return true; } catch (e) { return String(e); } })(),
      }));"""
    got = run_helpers(tmp_path, body_en)
    # shipped data: source_chapters is authoritative even where scene_ids disagrees
    assert got["sc12"] == ["CH_0009", "CH_0010"]   # CH_0010 （第三张纸条） must be reachable
    assert got["sc6"] == ["CH_0005", "CH_0006"]    # provenance superset of the partition
    assert got["sc3"] == ["CH_0003", "CH_0004"]    # CH_0004 lists only SC_0004 in scene_ids
    assert got["sc1"] == ["CH_0001"]
    assert got["fallback"] == ["CH_0007", "CH_0008"]   # no source_chapters -> scene_ids, sorted
    assert got["emptyInPartition"] == ["CH_0006", "CH_0007"]  # empty source [] -> fallback too
    assert got["empty"] == [] and got["unknown"] == [] and got["nullScene"] == [] and got["nullProject"] == []
    assert got["mixed"] == ["CH_0002", "CH_0003"]      # sorted by chapter number
    assert got["dupUnknown"] == ["CH_0005", "CH_0006"]  # [5,99,5,6] dedupes, drops unknown 99
    # en labels: number + records' Chinese titles, no invented translation
    assert got["label12full"] == "Ch.9–10 第二张纸条/第三张纸条"
    assert got["label12short"] == "Ch.9–10"
    assert got["label6full"] == "Ch.5–6 身份暴露/灭口"
    assert got["label1full"] == "Ch.1 穿越"
    assert got["label3full"] == "Ch.3–4 系统出现/囚徒困境"
    assert got["labelUnsorted"] == "Ch.9–10 第二张纸条/第三张纸条"   # defensive internal sort
    assert got["labelEmpty"] == "" and got["labelNullList"] == ""
    assert got["labelNonContig"] == "Ch.2, Ch.4"       # non-contiguous numbers never collapse to a range
    assert got["labelNonContigFull"] == "Ch.2, Ch.4 觉醒者/囚徒困境"
    assert got["labelNoTitle"] == "Ch.7"               # missing title: number only, no trailing space
    assert got["labelCHA"] == "Foo"                    # numberless chapter: title only, not dropped
    assert got["labelCHAshort"] == ""                  # nowhere to put a number that does not exist
    assert got["labelOverride"] == "Ch.5 身份暴露"      # source_chapter wins over chapter_id digits
    assert got["labelNullEntry"] == "Ch.1 穿越"        # null entries skipped, no throw
    assert got["labelNumTitle"] == "Ch.1"              # non-string title ignored (stringify guard)
    # three-state unity markers: true / false antonym / missing omitted (strict booleans)
    assert got["unityTT"] == "One place · Continuous time"
    assert got["unityFT"] == "Across places · Continuous time"
    assert got["unityTF"] == "One place · Time break"
    assert got["unityFF"] == "Across places · Time break"
    assert got["unityMissing"] == "" and got["unityNull"] == ""
    assert got["unitySuOnly"] == "One place" and got["unityTcOnly"] == "Time break"
    # present non-boolean unity: silent here, noted at mount
    assert got["unityNonBool1"] == "" and got["unityNonBool0"] == ""
    assert got["unitySC1"] == "Across places · Time break"  # SC_0001: su=false, tc=false
    assert got["unitySC2"] == "Across places · Continuous time"  # SC_0002: su=false, tc=true
    # malformed types: no throw, sane fallbacks
    assert got["srcString"] == ["CH_0001"]   # non-array source -> scene_ids fallback
    assert got["srcNumber"] == ["CH_0001"] and got["srcObject"] == ["CH_0001"]
    assert got["srcNullEntries"] == ["CH_0001"]
    assert got["chapterNullEntries"] == ["CH_0001"]
    assert got["chapterStringIds"] == []     # string scene_ids must not substring-match
    assert got["chaptersUnsorted"] == ["CH_0009", "CH_0010"]
    assert got["noThrow"] is True

    # --- second pass in zh-CN: every tr() branch executes ---
    zh = run_helpers(tmp_path, """
      global.document.documentElement.lang = 'zh-CN';
      const sceneOf = (id) => d.scenes.find((s) => s.scene_id === id);
      const chs12 = W.ndstgSceneChapters(d, sceneOf('SC_0012'));
      const chs1 = W.ndstgSceneChapters(d, sceneOf('SC_0001'));
      const noncontig = W.ndstgSceneChapters(d, {scene_id: 'Z', source_chapters: [2, 4]});
      const box20 = W.ndstgFocusBox(d, 20, W.ndstgClusterLayout(d, 20));
      const chapLabel = W.ndstgChapterLabel(box20.chapters);
      const sName = box20.scene.title || box20.scene.scene_id;
      const chapPart = chapLabel ? chapLabel + ' ' : '';
      console.log(JSON.stringify({
        label12full: W.ndstgChapterLabel(chs12),
        label12short: W.ndstgChapterLabel(chs12, false),
        label1full: W.ndstgChapterLabel(chs1),
        labelNonContigShort: W.ndstgChapterLabel(noncontig, false),
        labelNonContigFull: W.ndstgChapterLabel(noncontig),
        unityTT: W.ndstgSpacetimeLabel({spatially_unified: true, temporally_continuous: true}),
        unityFT: W.ndstgSpacetimeLabel({spatially_unified: false, temporally_continuous: true}),
        unityTF: W.ndstgSpacetimeLabel({spatially_unified: true, temporally_continuous: false}),
        unityFF: W.ndstgSpacetimeLabel({spatially_unified: false, temporally_continuous: false}),
        frameTitle: '焦点子图 · ' + chapPart + box20.scene.scene_id + ' · ' + sName,
        frameChapterId: box20.chapter?.chapter_id,
        frameChapters: (box20.chapters || []).map((c) => c.chapter_id),
      }));""")
    assert zh["label12full"] == "第9–10章 第二张纸条/第三张纸条"
    assert zh["label12short"] == "第9–10章"
    assert zh["label1full"] == "第1章 穿越"
    assert zh["labelNonContigShort"] == "第2章、第4章"
    assert zh["labelNonContigFull"] == "第2章、第4章 觉醒者/囚徒困境"
    assert zh["unityTT"] == "同一地点 · 时间连续"
    assert zh["unityFT"] == "跨地点 · 时间连续"
    assert zh["unityTF"] == "同一地点 · 时间断层"
    assert zh["unityFF"] == "跨地点 · 时间断层"
    assert zh["frameTitle"] == "焦点子图 · 第9–10章 第二张纸条/第三张纸条 SC_0012 · 粉红酒店三纸条与狙杀意外"
    assert zh["frameChapterId"] == "CH_0009"            # first chapter kept for old callers
    assert zh["frameChapters"] == ["CH_0009", "CH_0010"]


def test_shipped_cluster_fallbacks_and_rings(tmp_path):
    got = run_helpers(tmp_path, """
      const mkE = (id, type, x, y, loc, tick = 1) => ({entity_id: id, entity_type: type,
        lifespan_ticks: [1, 99], viz_base: {canvas_pos: {x, y}},
        state_timeline: [{tick, scene_id: 'S1', ...(loc ? {location_id: loc} : {}),
          viz_state: {color: '#123456'}}]});
      const proj = {entities: [
          mkE('L', 'location', 0.5, 0.5, 'L'), mkE('FOCUS', 'character', 0.1, 0.1, 'L'),
          mkE('NOLOC', 'character', 0.2, 0.9, null),
          mkE('CTX', 'character', 0.9, 0.2, 'L2')],
        scenes: [{scene_id: 'S1', tick_range: [1, 2], primary_location_id: 'L',
          participant_ids: ['FOCUS', 'NOLOC']}],
        chapters: [{chapter_id: 'CH_0001', scene_ids: ['S1']}], edges: []};
      proj.entities.push(mkE('L2', 'location', 0.9, 0.5, 'L2'));
      const L = W.ndstgClusterLayout(proj, 1);
      const dist = (a, b) => Math.hypot(L.get(a).x - b.x, L.get(a).y - b.y);
      const c = L.get('L');
      console.log(JSON.stringify({
        nolocAnchor: L.get('NOLOC')?.anchorId,
        focusDist: Math.round(Math.hypot(L.get('FOCUS').x - c.x, L.get('FOCUS').y - c.y)),
        focusFocus: L.get('FOCUS')?.focus, ctxFocus: L.get('CTX')?.focus,
        allClamped: [...L.values()].every((p) => p.x >= 72 && p.x <= 808 && p.y >= 44 && p.y <= 516),
      }));""")
    assert got["nolocAnchor"] == "L"          # no location_id -> primary anchor
    assert got["focusFocus"] is True and got["ctxFocus"] is False
    assert 120 <= got["focusDist"] <= 180     # r1 band for a centred anchor (f large)
    assert got["allClamped"] is True


def test_ring_formula_pinned_and_two_ring_split(tmp_path):
    """ndstgRingR1 follows min(158, max(132, f-96)) exactly at several free spaces
    (a constant-150 mutant fails), and >6 focus members split onto ring 2.
    """
    got = run_helpers(tmp_path, """
      const r1 = [440, 300, 250, 200, 160, 140, 120, 100].map((f) =>
        W.ndstgRingR1({x: f, y: 280}));
      const mkE = (id, type, x, y, loc, name) => ({entity_id: id, entity_type: type,
        canonical_name: name || id, lifespan_ticks: [1, 99],
        viz_base: {canvas_pos: {x, y}},
        state_timeline: [{tick: 1, scene_id: 'S1', location_id: loc,
          viz_state: {color: '#123456'}}]});
      const parts = ['P1','P2','P3','P4','P5','P6','P7','P8'];
      const ents = [mkE('L', 'location', 0.5, 0.5, 'L', 'L')];
      for (const id of parts) ents.push(mkE(id, 'character', 0.5, 0.5, 'L', id));
      const proj = {entities: ents,
        scenes: [{scene_id: 'S1', tick_range: [1, 2], primary_location_id: 'L',
          participant_ids: parts}],
        chapters: [{chapter_id: 'CH_0001', scene_ids: ['S1']}], edges: []};
      const L = W.ndstgClusterLayout(proj, 1);
      const c = L.get('L');
      const dists = parts.map((id) => Math.round(Math.hypot(L.get(id).x - c.x, L.get(id).y - c.y)));
      // pairwise disjoint rendered pills across both rings (half 52x19 for 2-char names)
      const rects = parts.map((id) => { const p = L.get(id);
        return {id, x0: p.x - 52, x1: p.x + 52, y0: p.y - 19, y1: p.y + 19}; });
      let hits = 0;
      for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
        const a = rects[i], b = rects[j];
        if (a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1) hits++;
      }
      console.log(JSON.stringify({r1, dists, hits,
        focus: parts.map((id) => !!L.get(id).focus)}));""")
    assert got["r1"] == [158, 158, 154, 132, 132, 132, 132, 132], got["r1"]
    # centred anchor: f = 280 -> r1 = 158; first six on ring 1, P7/P8 on ring 2 (r1+96)
    inner, outer = got["dists"][:6], got["dists"][6:]
    assert all(140 <= d <= 175 for d in inner), got["dists"]
    assert all(240 <= d <= 270 for d in outer), got["dists"]
    assert got["hits"] == 0 and all(got["focus"])


def test_forced_crowded_layout_flags_degraded(tmp_path):
    """A world packed with pills must degrade loudly, never silently: every
    fallback placement is recorded with a kind on the layout, and strict-zone
    context still lands outside the frame zone (overlap beats in-frame).
    """
    got = run_helpers(tmp_path, """
      const mkE = (id, type, x, y, loc, name) => ({entity_id: id, entity_type: type,
        canonical_name: name || id, lifespan_ticks: [1, 99],
        viz_base: {canvas_pos: {x, y}},
        state_timeline: [{tick: 1, scene_id: 'S1', location_id: loc,
          viz_state: {color: '#123456'}}]});
      const ents = [mkE('L', 'location', 0.99, 0.99, 'L', 'L')];
      // 40 long-named context pills at one far anchor: the ring/grid cannot fit them
      // all near that anchor, so fallbacks must fire and be flagged.
      ents.push(mkE('L2', 'location', 0.01, 0.01, 'L2', 'L2'));
      const ctx = [];
      for (let i = 0; i < 40; i++) {
        const id = 'C' + i;
        ents.push(mkE(id, 'character', 0.01, 0.01, 'L2', '长名字实体编号' + i));
        ctx.push(id);
      }
      // four focus members at the far corner anchor (clamped ring, tight)
      for (const id of ['F1','F2','F3','F4']) ents.push(mkE(id, 'character', 0.99, 0.99, 'L', id));
      const proj = {entities: ents,
        scenes: [{scene_id: 'S1', tick_range: [1, 2], primary_location_id: 'L',
          participant_ids: ['F1','F2','F3','F4']}],
        chapters: [{chapter_id: 'CH_0001', scene_ids: ['S1']}], edges: []};
      const L = W.ndstgClusterLayout(proj, 1);
      const box = W.ndstgFocusBox(proj, 1, L);
      const kinds = {};
      for (const [id, k] of (L.degraded || [])) kinds[id] = k;
      let inFrame = 0;
      const rectOf = (p, hw, hh) => ({x0: p.x - hw, x1: p.x + hw, y0: p.y - hh, y1: p.y + hh});
      for (const id of ctx) {
        const p = L.get(id);
        if (!p || !box) continue;
        const r = rectOf(p, 95, 19);
        if (r.x0 < box.x + box.w && box.x < r.x1 && r.y0 < box.y + box.h && box.y < r.y1) inFrame++;
      }
      // every member's spot finite even under crowding
      const finite = [...L.values()].every((p) => Number.isFinite(p.x) && Number.isFinite(p.y));
      console.log(JSON.stringify({degraded: (L.degraded || new Map()).size, kinds,
        inFrame, finite, hasBox: !!box}));""")
    assert got["finite"] is True and got["hasBox"] is True
    assert got["degraded"] > 0, got          # fallbacks are flagged, not silent
    assert set(got["kinds"].values()) <= {"overlap", "in-frame", "far-from-anchor"}
    assert got["inFrame"] == 0, got         # context kept out of the frame zone


def test_nonfinite_spots_and_focusbox_guards(tmp_path):
    """NaN canvas_pos must not poison spots or the focus box: toWorld falls back
    to centre, spots stay finite, and a layout with no finite members yields a
    null box (never a NaN box that kills fitView)."""
    got = run_helpers(tmp_path, """
      const mkE = (id, type, x, y, loc) => ({entity_id: id, entity_type: type,
        canonical_name: id, lifespan_ticks: [1, 99], viz_base: {canvas_pos: {x, y}},
        state_timeline: [{tick: 1, scene_id: 'S1', location_id: loc,
          viz_state: {color: '#123456'}}]});
      const proj = {entities: [
          mkE('L', 'location', NaN, NaN, 'L'), mkE('A', 'character', NaN, 0.3, 'L'),
          mkE('B', 'character', 0.2, undefined, 'L')],
        scenes: [{scene_id: 'S1', tick_range: [1, 2], primary_location_id: 'L',
          participant_ids: ['A', 'B']}],
        chapters: [{chapter_id: 'CH_0001', scene_ids: ['S1']}], edges: []};
      const L = W.ndstgClusterLayout(proj, 1);
      const box = W.ndstgFocusBox(proj, 1, L);
      const allFinite = [...L.values()].every((p) => Number.isFinite(p.x) && Number.isFinite(p.y));
      const noName = W.ndstgRealHalf({entity_type: 'character'});
      const badBox = W.ndstgFocusBox(proj, 1, new Map([['L', {x: NaN, y: NaN, anchorId: 'L'}]]));
      console.log(JSON.stringify({allFinite, boxNull: box === null,
        boxFinite: box ? [Number.isFinite(box.w), Number.isFinite(box.h), box.w > 0] : null,
        noName, badBoxNull: badBox === null}));""")
    assert got["allFinite"] is True
    assert got["badBoxNull"] is True        # no finite member -> null, not NaN box
    assert got["noName"] == [52, 19]        # missing name/id -> base pill, no throw
    assert got["boxNull"] is False and got["boxFinite"] == [True, True, True]


def test_half_formula_pinned_in_source():
    """The panel test's duplicated name-length constants must match workbench.js,
    so a *14 -> *10 mutant in the renderer fails here even if Node helpers pass."""
    src = WORKBENCH_JS.read_text(encoding="utf-8")
    assert "64 + String(e?.canonical_name || e?.entity_id || \"\").length * 14" in src
    assert "Math.max(104," in src
    # frame box must not reintroduce the fixed 76 for characters
    assert '"character" ? 76' not in src and "? 76 :" not in src


def test_shipped_focus_membership_tightened_and_pills_disjoint(tmp_path):
    """Focus predicate (participant AND anchored at primary) + rendered pills disjoint.

    Regression for the crowding fix: the funeral frame previously admitted the two
    participants anchored at the hall (7 members); the hotel frame admitted 15. Rendered
    shape rects (character half-width from the shipped pill formula, location 88x28) of
    focus members must be pairwise disjoint and inside the world at the crowded ticks.
    """
    got = run_helpers(tmp_path, """
      const halfOf = (e) => e.entity_type === 'location' ? [88, 28]
        : e.entity_type === 'character'
          ? [Math.max(104, 64 + (e.canonical_name || e.entity_id).length * 14) / 2, 19] : [19, 19];
      const byId = new Map(d.entities.map((e) => [e.entity_id, e]));
      const audit = (tick) => {
        const L = W.ndstgClusterLayout(d, tick);
        const box = W.ndstgFocusBox(d, tick, L);
        const rects = (box?.members || []).map((id) => { const p = L.get(id), e = byId.get(id);
          const [hw, hh] = halfOf(e);
          return {id, x0: p.x - hw, x1: p.x + hw, y0: p.y - hh, y1: p.y + hh}; });
        let hits = 0;
        for (let i = 0; i < rects.length; i++) for (let j = i + 1; j < rects.length; j++) {
          const a = rects[i], b = rects[j];
          if (a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1) hits++;
        }
        const clipped = rects.filter((r) => r.x0 < 0 || r.y0 < 0 || r.x1 > 880 || r.y1 > 560)
          .map((r) => r.id);
        return {members: [...(box?.members || [])].sort(), hits, clipped};
      };
      console.log(JSON.stringify({t10: audit(10), t12: audit(12), t19: audit(19), t20: audit(20)}));""")
    assert got["t10"]["members"] == ["ENT_GAOYANG", "ENT_HUANGQI", "ENT_QINGLING",
                                     "LOC_FUNERAL_TEAROOM"]
    assert "ENT_TEACHER" not in got["t10"]["members"]       # hall-anchored participant: context
    assert "ENT_LI_PARENTS" not in got["t10"]["members"]
    assert got["t19"]["members"] == ["ENT_FATCLERK", "ENT_QINGLING", "ENT_WANGZIKAI",
                                     "LOC_PINK_HOTEL"]      # Gao at bridge, lookout unarrived
    assert got["t20"]["members"] == ["ENT_FATCLERK", "ENT_GAOYANG", "ENT_QINGLING",
                                     "ENT_WANGZIKAI", "LOC_PINK_HOTEL"]
    for tick in ("t10", "t12", "t19", "t20"):
        assert got[tick]["hits"] == 0, (tick, got[tick])
        assert got[tick]["clipped"] == [], (tick, got[tick])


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


def test_demo_data_file_is_served_as_static_js(tmp_path):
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
