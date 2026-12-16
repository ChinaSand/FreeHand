"""Real browser workbench and cross-port draft recovery; no model APIs."""
from __future__ import annotations

import json
from pathlib import Path

from freehand import server, session
from test_server import Client
import test_web_e2e as e2e
import test_workbench as wb
from test_workbench import create, git
from repl_driver import wait_until
from browser_ui import click as ui_click, review_screenshots

chrome_page = e2e.chrome_page
client = wb.client


def start(page, client, sid):
    page.navigate(server.address(client.httpd, client.hub) + "#" + sid)
    page.wait_for(f"view.session === {json.dumps(sid)} && Boolean(view.state) && Boolean(window.freehandWorkbench)")


def test_workbench_panels_file_csv_git_and_safe_review(client, chrome_page):
    sid = create(client)
    cwd = client.hub.cwd
    git(cwd, "init", "-b", "main")
    (cwd / "data.csv").write_text('name,value\n"A,B","<img src=x onerror=alert(1)>"\n')
    git(cwd, "add", ".")
    git(cwd, "commit", "-m", "initial")
    (cwd / "data.csv").write_text('name,value\n"A,B","new"\n')
    start(chrome_page, client, sid)
    chrome_page.eval("freehandWorkbench.open('files')")
    chrome_page.wait_for("Boolean(document.querySelector('.file-row'))")
    assert "data.csv" in chrome_page.eval("document.querySelector('.file-tree').textContent")
    chrome_page.eval("document.querySelector('.file-name').click()")
    chrome_page.wait_for("Boolean(document.querySelector('.data-table'))")
    assert "A,B" in chrome_page.eval("document.querySelector('.data-table').textContent")
    for key in ("git", "tasks", "workspaces", "usage", "trash", "skills", "appearance", "health",
      "preview"):
        chrome_page.eval(f"freehandWorkbench.open({json.dumps(key)})")
        chrome_page.wait_for("[...document.querySelectorAll('.workbench')].some((w) => w.isConnected "
                             f"&& w.dataset.section === {json.dumps(key)})")
        assert not chrome_page.eval("Boolean(document.querySelector('.wb-error'))"), key
    chrome_page.eval("document.querySelector('#dialog').close()")                    # the settings window
    chrome_page.eval("freehandWorkbench.open('git')")
    chrome_page.eval("[...document.querySelectorAll('.git-files button')][0].click()")
    chrome_page.wait_for("document.querySelector('.git-patch')?.textContent.includes('+')")
    chrome_page.eval("void freehandWorkbench.feedback('data.csv', '2')")
    chrome_page.wait_for("document.querySelector('#dialog').open")
    chrome_page.eval("document.querySelector('#dialog input').value = 'Please keep the original header'; "
                     "document.querySelector('#dialog form').requestSubmit()")
    chrome_page.wait_for("input.value.includes('Please keep the original header')")
    assert "data.csv:2" in chrome_page.eval("input.value")
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_atlas_is_the_ndstg_spacetime_graph(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    probe = chrome_page.eval("""
      (() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
        const g = d.entities.find((e) => e.entity_id === 'ENT_GAOYANG');
        const li = d.entities.find((e) => e.entity_id === 'ENT_LIWEIWEI');
        const vis1 = W.ndstgVisible(d, 1), vis10 = W.ndstgVisible(d, 10), vis20 = W.ndstgVisible(d, 20);
        const layout = W.ndstgLayout([{entity_id:'A', viz_base:{}},
          {entity_id:'B', viz_base:{canvas_pos:{x:0.9,y:0.5}}}]);
        const rev = W.ndstgLayout([{entity_id:'B', viz_base:{canvas_pos:{x:0.9,y:0.5}}},
          {entity_id:'A', viz_base:{}}]);
        return {ticks: d.ticks.length, scenes: d.scenes.length, entities: d.entities.length,
          edges: d.edges.length, g1: W.ndstgStateAt(g, 1)?.viz_state?.status_tag,
          g2tick: W.ndstgStateAt(g, 2)?.tick, g5luck: W.ndstgStateAt(g, 5)?.custom_attrs?.luck_points,
          liBefore: W.ndstgStateAt(li, 2), liAt5: W.ndstgStateAt(li, 5)?.viz_state?.status_tag,
          liFaded20: vis20.byId.get('ENT_LIWEIWEI')?.faded,
          v1nodes: vis1.nodes.map((n) => n.entity.entity_id).sort(),
          v10faded: vis10.edges.filter((e) => e.faded).map((e) => e.edge.edge_id).sort(),
          v10live: vis10.edges.filter((e) => !e.faded).map((e) => e.edge.edge_id).sort(),
          v20edges: vis20.edges.length,
          sceneAt10: W.ndstgSceneAt(d, 10)?.scene_id,
          layoutB: layout.get('B'), layoutBrev: rev.get('B'), layoutA: layout.get('A')}; })()""")
    assert probe["ticks"] == 20 and probe["scenes"] == 12
    assert probe["entities"] == 49 and probe["edges"] == 33
    assert probe["g1"] == "普通人" and probe["g2tick"] == 2 and probe["g5luck"] == 3
    assert probe["liBefore"] is None and probe["liAt5"] == "已死亡" and probe["liFaded20"] is True
    assert probe["v1nodes"] == ["ENT_FAMILY_DAD", "ENT_FAMILY_GRANDMA", "ENT_FAMILY_GRANDPA",
                                "ENT_FAMILY_MOM", "ENT_GAOYANG", "ENT_PATIENT", "ENT_SISTER",
                                "ITEM_PISTOL", "LOC_GAOYANG_HOME", "LOC_NIGHT_ROAD"]
    assert probe["v10live"] == ["EDGE_INT_003", "EDGE_INT_004", "EDGE_INT_005", "EDGE_INT_007",
                                "EDGE_INT_TEACHER_LIPARENTS", "EDGE_KIN_GRANDMA",
                                "EDGE_KIN_GRANDPA", "EDGE_KIN_SISTER", "EDGE_SPATIAL_003"]
    assert probe["v10faded"] == ["EDGE_INT_001", "EDGE_INT_002", "EDGE_SPATIAL_001"]
    assert probe["v20edges"] == 33
    assert probe["sceneAt10"] == "SC_0006"
    assert probe["layoutB"] == probe["layoutBrev"] and probe["layoutB"]["x"] > 550   # honoured, order-free
    assert probe["layoutA"]["x"] < 640

    chrome_page.eval("freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("document.querySelectorAll('.ndstg-node').length === 49")
    assert chrome_page.eval("document.querySelector('.drawer-tabs button.on').textContent") \
        == "Spacetime Atlas"
    # exact provenance label (locale en in this browser profile)
    assert chrome_page.eval("document.querySelector('.ndstg-source').textContent") \
        == "Demo data: extracted from 《异兽迷城》 chapters 1-10, per NDSTG v4.0 Schema"
    # legend: present types (incl. Item now that props are entities) + belonging edge + rule-anchor note
    legend = chrome_page.eval("[...document.querySelectorAll('.ndstg-legend-item')].map((s) => s.textContent.trim())")
    # exact set: demo types/categories + belonging edge + rule-anchor note
    assert set(legend) == {"Character", "Location", "Faction / rule", "Item", "Spatial topology",
                           "Interaction", "Belongs to place",
                           "Rules without a place hang on the scene's main place"}
    # no flat chapter list anymore: chapters live in the rail (回次) and frame title
    assert chrome_page.eval("document.querySelectorAll('.ndstg-chapter').length") == 0
    assert chrome_page.eval("document.querySelectorAll('.ndstg-rail-col').length") == 12
    assert chrome_page.eval("document.querySelectorAll('.ndstg-node').length") == 49
    # transport bar: play/restart/prev/next + range + mono readout n/total
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-controls .ndstg-play'))")
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-controls .ndstg-restart'))")
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-controls .ndstg-prev'))")
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-controls .ndstg-next'))")
    readout = chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    assert readout == "SC_0012 · Tick 20/20"
    assert "粉红酒店" in chrome_page.eval("document.querySelector('.ndstg-state-title').textContent")
    # hard assertion: CH_0010 （第三张纸条） is visible for SC_0012 in rail, frame and meta
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0012] .ndstg-rail-top')"
                            ".textContent") == "SC_0012 · Ch.9–10"
    assert "Ch.9–10" in chrome_page.eval("document.querySelector('.ndstg-frame-title').textContent")
    assert "第三张纸条" in chrome_page.eval("document.querySelector('.ndstg-state-meta').textContent")
    # 132px column cannot overflow: text clips inside the column box
    narrow = chrome_page.eval("""(() => { const c = document.querySelector('.ndstg-rail-col[data-scene=SC_0012]');
      const t = c.querySelector('.ndstg-rail-top');
      return {colW: c.getBoundingClientRect().width, topScroll: t.scrollWidth, topClient: t.clientWidth}; })()""")
    assert narrow["colW"] >= 130 and narrow["topScroll"] <= narrow["topClient"] + 1
    # shipped data is clean: NO red skipped note at all (provenance/partition divergence
    # is legitimate and silent; only real defects report). Exact absence, not substring.
    assert chrome_page.eval("document.querySelector('.ndstg-skipped')") is None
    # forced 132px truncation: computed clipping on the header + full label on the
    # clipped span itself (top title), even where full differs from short
    forced = chrome_page.eval("""(() => { const c = document.querySelector('.ndstg-rail-col[data-scene=SC_0012]');
      const t = c.querySelector('.ndstg-rail-top'); const cs = getComputedStyle(t);
      c.style.maxWidth = '132px'; c.style.width = '132px';
      return {overflow: cs.overflow, textOverflow: cs.textOverflow, whiteSpace: cs.whiteSpace,
        scroll: t.scrollWidth, client: t.clientWidth, topTitle: t.title}; })()""")
    assert forced["textOverflow"] == "ellipsis" and forced["whiteSpace"] == "nowrap" \
        and forced["overflow"] == "hidden"
    assert forced["client"] <= 132 and forced["scroll"] >= forced["client"]  # clipped or exact-fit
    assert forced["topTitle"] == "Ch.9–10 第二张纸条/第三张纸条 · SC_0012"
    # single-chapter branch: top title still non-empty; range title carries the full
    # label because full (with title) differs from the numbers-only short form
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0001] .ndstg-rail-top')"
                            ".title") == "Ch.1 穿越 · SC_0001"
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0001] .ndstg-rail-range')"
                            ".title") == "Ch.1 穿越 · Scene T1-2"
    # shapes: location cards + character pills are rects, rules polygons, characters have discs
    shapes = chrome_page.eval("""
      [...document.querySelectorAll('.ndstg-node')].map((g) => {
        const s = g.querySelector('.ndstg-shape');
        return s ? s.tagName.toLowerCase() : ''; })""")
    assert shapes.count("rect") == 35 and shapes.count("polygon") == 14
    assert chrome_page.eval("document.querySelectorAll('.ndstg-disc').length") == 17
    assert chrome_page.eval("document.querySelectorAll('.ndstg-pin').length") == 18
    # items render as filled diamonds (CRITICAL fix): points set + fill == viz color
    item_render = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo;
      const out = {};
      for (const id of ['ITEM_SNIPER', 'ITEM_TANGDAO']) {
        const g = document.querySelector(`.ndstg-node[data-id="${id}"]`);
        const s = g && g.querySelector('.ndstg-item-poly');
        const st = d.entities.find((e) => e.entity_id === id)?.state_timeline?.slice(-1)[0];
        const r = s ? s.getBoundingClientRect() : null;
        out[id] = {pts: s ? s.getAttribute('points') : null, fill: s ? s.getAttribute('fill') : null,
                   expect: st?.viz_state?.color, display: g ? g.style.display : 'missing',
                   rect: r ? [r.width, r.height] : null};
      }
      return out; })()""")
    for _iid, _info in item_render.items():
        assert _info["pts"] and len(_info["pts"].split()) == 4, (_iid, _info)
        assert _info["fill"] == _info["expect"], (_iid, _info)
        assert _info["display"] != "none", (_iid, _info)
        assert _info["rect"] and _info["rect"][0] > 0 and _info["rect"][1] > 0, (_iid, _info)
    # anchors separated at fit zoom (DOM rects): no two visible location cards overlap
    anchor_overlap = chrome_page.eval("""(() => { const cards = [...document.querySelectorAll('.ndstg-node')]
        .filter((g) => g.style.display !== 'none' && g.querySelector('.ndstg-anchor-card'))
        .map((g) => ({id: g.dataset.id, r: g.querySelector('.ndstg-anchor-card').getBoundingClientRect()}));
      let bad = null;
      for (let i = 0; i < cards.length && !bad; i++) for (let j = i + 1; j < cards.length; j++) {
        const a = cards[i].r, b = cards[j].r;
        if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom)
          { bad = [cards[i].id, cards[j].id]; break; }
      }
      return bad; })()""")
    assert anchor_overlap is None, anchor_overlap
    # focus frame names the current scene; zoom controls exist with a percentage
    assert "Ch.9–10" in chrome_page.eval("document.querySelector('.ndstg-frame-title').textContent")
    frame_geom = chrome_page.eval("""(() => { const r = document.querySelector('.ndstg-frame-rect');
      return {w: Number(r.getAttribute('width')), h: Number(r.getAttribute('height')),
        tick: document.querySelector('.ndstg-frame-tick').textContent,
        title: document.querySelector('.ndstg-frame-title').textContent}; })()""")
    assert frame_geom["w"] > 100 and frame_geom["h"] > 60       # a real frame, not a degenerate rect
    assert frame_geom["tick"] == "Tick 20/20"
    # long titles truncate with an ellipsis, keep the scene id, and carry the full
    # text on <title>/aria-label (item 11); title bbox must sit inside the strip/world
    title_geom = chrome_page.eval("""(() => { const t = document.querySelector('.ndstg-frame-title');
      const strip = document.querySelector('.ndstg-frame-strip');
      const tickEl = document.querySelector('.ndstg-frame-tick');
      const tr = t.getBoundingClientRect(), sr = strip.getBoundingClientRect();
      const kr = tickEl.getBoundingClientRect();
      return {shown: (t.childNodes[0]?.textContent || ''), full: t.getAttribute('aria-label'),
        titleChild: t.querySelector('title')?.textContent,
        titleRect: [tr.left, tr.right, tr.top, tr.bottom], stripRect: [sr.left, sr.right, sr.top, sr.bottom],
        insideStrip: tr.left >= sr.left - 1 && tr.right <= sr.right + 1
          && tr.top >= sr.top - 1 && tr.bottom <= sr.bottom + 1,
        tickDisjoint: !(tr.left < kr.right && kr.left < tr.right
          && tr.top < kr.bottom && kr.top < tr.bottom),
        stripOn: getComputedStyle(document.querySelector('.ndstg-frame'))
          .pointerEvents}; })()""")
    assert (title_geom["shown"].startswith("Focus subgraph · Ch.9–10")
        or title_geom["shown"].startswith("Ch.9–10")) \
        and title_geom["shown"].endswith("…"), title_geom
    assert "SC_0012" in title_geom["shown"] and title_geom["full"] \
        and "SC_0012" in title_geom["full"] and title_geom["titleChild"] == title_geom["full"]
    if title_geom["shown"].endswith("…"):
        assert title_geom["shown"] != title_geom["full"]        # truly truncated
    assert title_geom["insideStrip"] is True and title_geom["tickDisjoint"] is True, title_geom
    assert title_geom["stripOn"] == "none"                       # frame group click-through
    pct0 = chrome_page.eval("parseInt(document.querySelector('.ndstg-zoom-pct').textContent)")
    assert 40 <= pct0 <= 200                                   # fitView ran at open; exact value is viewport-dependent
    chrome_page.eval("document.querySelector('.ndstg-zoomctl .btn:nth-child(3)').click()")
    pct1 = chrome_page.eval("parseInt(document.querySelector('.ndstg-zoom-pct').textContent)")
    assert abs(pct1 - min(200, pct0 * 1.25)) <= 1              # '+' zooms by 1.25, clamped at 200% (display rounds)
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')].find(b => b.textContent === 'Fit').click()")

    # rewind to tick 1: only tick-1 entities placed, 李薇薇 absent, exact summary survives
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '1'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 1/20')")
    assert chrome_page.eval("[...document.querySelectorAll('.ndstg-node')]"
                            ".filter((g) => g.style.display !== 'none').length") == 10
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_LIWEIWEI]').style.display") == "none"
    # state block: scene factual_summary is the main text; the tick line stays one row
    assert chrome_page.eval("document.querySelector('.ndstg-state-summary').textContent") == \
        ("高阳骑车回家被穿病号服的“精神病人”撞翻，对方抓肩喊“怪物！到处都是怪物！快跑！别相信任何人”，"
         "随即被警察一枪击毙；当晚安眠药做梦回四岁夏夜，隔门缝看见爷爷房内粗大鳞手的怪物，翌日爷爷“离世”、遗体仿佛有一只手残缺（ch1:111 仿佛，高阳疑问式回顾）。"
         " 原生家庭五口（爷爷奶奶爸妈妹妹）于穿越清晨饭桌首现（第1章:9-31）；梦境段地点记LOC_GAOYANG_HOME。"
         "新闻两名护士为标题所指无名受害者，不建实体（第1章:71）。")
    assert chrome_page.eval("document.querySelector('.ndstg-state-tick').textContent") == \
        "Tick 1 · 高阳骑车回家途中被逃跑的精神病男人撞翻，对方抓肩警告“到处都是怪物，别相信任何人”，随即被警察当场击毙。"
    assert chrome_page.eval("document.querySelector('.ndstg-state-title').textContent") == "夜路警告与梦回爷爷房"
    # rail/frame identify every source chapter (SC_0001 is single-chapter here);
    # meta also carries the chapter label + its own tick range + unity markers
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0001] .ndstg-rail-top')"
                            ".textContent") == "SC_0001 · Ch.1"
    meta1 = chrome_page.eval("document.querySelector('.ndstg-state-meta').textContent")
    assert "Ch.1 穿越" in meta1 and "Ch.1 T1-2" in meta1 and "Across places" in meta1 and "Time break" in meta1
    # 高阳 clusters at 夜路 at tick 1 and migrates to 达万广场 at tick 3 (his location_id)
    def dist(a, b):
        return chrome_page.eval(f"""(() => {{ const T = (s) => s.match(/-?[0-9.]+/g).map(Number);
          const pa = T(document.querySelector('.ndstg-node[data-id={a}]').getAttribute('transform'));
          const pb = T(document.querySelector('.ndstg-node[data-id={b}]').getAttribute('transform'));
          return Math.hypot(pa[0] - pb[0], pa[1] - pb[1]); }})()""")
    assert dist("ENT_GAOYANG", "LOC_NIGHT_ROAD") < 160
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '3'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 3/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=LOC_NIGHT_ROAD]')"
                            ".style.display") == ""          # anchor persists after its scene
    assert dist("ENT_GAOYANG", "LOC_DAWAN_PLAZA") < 160

    # scene SC_0006 via the rail bounds the cursor to ticks 10-11; state block merges meta+summary
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    info = chrome_page.eval("document.querySelector('.ndstg-state').textContent")
    assert "殡仪馆茶水间摊牌" in info and "傍晚7点" in info and "present" in info
    assert "殡仪馆茶水间" in info and "双重人格" in info
    # SC_0006 spans Ch.5+Ch.6: meta names both with titles and each chapter's own
    # range (never the scene range dressed as a chapter range); unity both true here
    meta6 = chrome_page.eval("document.querySelector('.ndstg-state-meta').textContent")
    assert "Ch.5–6 身份暴露/灭口" in meta6
    assert "Ch.5 T9-11" in meta6 and "Ch.6 T12-13" in meta6
    assert "Across places" in meta6 and "Continuous time" in meta6
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006] .ndstg-rail-top')"
                            ".textContent") == "SC_0006 · Ch.5–6"
    assert "Ch.5–6" in chrome_page.eval("document.querySelector('.ndstg-frame-title').textContent")
    # rail column title attribute carries the full chapter label for the 132px column
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0012] .ndstg-rail-range')"
                            ".title") == "Ch.9–10 第二张纸条/第三张纸条 · Scene T19-20"
    # factual_summary is scene-level: same across ticks 10/11, only the tick row changes.
    # Exact equality against the shipped SC_0006 string (not merely stability).
    summary10 = chrome_page.eval("document.querySelector('.ndstg-state-summary').textContent")
    assert summary10 == ("遗体告别会后，青灵在茶水间坦白双重人格（次人格青翎）、人兽比例为1:10000"
                         "（10000个兽中才有1个人）、兽只杀觉醒者的规则，并以刀片抵喉自证；话音未落黄警官推门问"
                         "“你们说的兽，是什么？”，高阳以游戏搪塞，黄警官接水试探后含笑离去，青灵提议先灭口。"
                         " 场景分记灵堂（LOC_HALL）与茶水间（LOC_FUNERAL_TEAROOM）两地点，spatially_unified=false；"
                         "李薇薇父母黑西装礼服站棺旁鞠躬（ENT_LI_PARENTS，hedged 建模）。")
    tick10 = chrome_page.eval("document.querySelector('.ndstg-state-tick').textContent")
    assert tick10.startswith("Tick 10 · ")
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '11'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 11/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-state-summary').textContent") == summary10
    tick11 = chrome_page.eval("document.querySelector('.ndstg-state-tick').textContent")
    assert tick11.startswith("Tick 11 · ") and tick11 != tick10
    # back inside the scene for the clamp checks below
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    assert chrome_page.eval("[...document.querySelectorAll('.ndstg-part-chip')].map(c => c.dataset.id)") \
        == ["ENT_GAOYANG", "ENT_QINGLING", "ENT_HUANGQI", "ENT_TEACHER", "ENT_LI_PARENTS"]
    assert "SC_0006" in chrome_page.eval("document.querySelector('.ndstg-frame-title').textContent")
    # false unity booleans read as their antonyms, never dropped (SC_0002: su=false, tc=true)
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0002]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 3/20')")
    meta2 = chrome_page.eval("document.querySelector('.ndstg-state-meta').textContent")
    assert "Across places" in meta2 and "Continuous time" in meta2
    # provenance/partition divergence (SC_0003/0006/0010) is legitimate: still no
    # skipped note on shipped data — source_chapters displays silently.
    assert chrome_page.eval("document.querySelector('.ndstg-skipped')") is None
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col.on').dataset.scene") == "SC_0006"
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col.on .ndstg-rail-head')"
                            ".style.display") == ""
    live = chrome_page.eval("""
      [...document.querySelectorAll('.ndstg-edge-interact')]
        .filter((l) => l.style.display !== 'none' && !l.classList.contains('faded'))
        .map((l) => l.dataset.edge).sort()""")
    assert live == ["EDGE_INT_003", "EDGE_INT_004", "EDGE_INT_005", "EDGE_INT_007",
                "EDGE_INT_TEACHER_LIPARENTS", "EDGE_KIN_GRANDMA", "EDGE_KIN_GRANDPA",
                "EDGE_KIN_SISTER"]
    # dragging past the scene end clamps back inside 10-11
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '20'; "
                     "r.dispatchEvent(new Event('input')); })()")
    assert "Tick 11/20" in chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    # next/previous scene buttons step scenes under the bound; restart clears it
    chrome_page.eval("document.querySelector('.ndstg-next').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 12/20')")
    chrome_page.eval("document.querySelector('.ndstg-prev').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")

    # play from the scene end stops at the scene end; button + aria reset
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-play').textContent.includes('Play') "
                         "&& document.querySelector('.ndstg-play').getAttribute('aria-pressed') === 'false'")
    assert "Tick 11/20" in chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    # toggle off mid-play
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-play').getAttribute('aria-pressed') === 'true'")
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-play').getAttribute('aria-pressed') === 'false'")

    # restart clears the scene bound: cursor can reach tick 20 again, anchors still present
    chrome_page.eval("document.querySelector('.ndstg-restart').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 1/20')")
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '20'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 20/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_LIWEIWEI]')"
                            ".classList.contains('faded')")
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_LIWEIWEI]').style.display") == ""
    # 夜路 anchor persists (unfaded) long after its tick-1 scene
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=LOC_NIGHT_ROAD]')"
                            ".classList.contains('faded')") is False
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=LOC_NIGHT_ROAD]')"
                            ".style.display") == ""

    # clicking an interaction edge jumps to its scene start and selects its source;
    # it also stops playback (jumpScene semantics), so playing again from there
    # advances inside the new scene rather than the old position
    chrome_page.eval("document.querySelector('.ndstg-hit[data-edge=EDGE_INT_005]')"
                     ".dispatchEvent(new MouseEvent('click', {bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    assert chrome_page.eval("document.querySelector('.ndstg-play').getAttribute('aria-pressed')") == "false"
    assert "青灵" in chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 11/20')")
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-play').getAttribute('aria-pressed') === 'false'")
    # clicking a belonging edge selects its entity
    chrome_page.eval("document.querySelector('.ndstg-hit[data-edge=\"belong:ENT_HUANGQI\"]')"
                     ".dispatchEvent(new MouseEvent('click', {bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail-body').textContent.includes('黄琦')")

    # pills at tick 10: live focus interaction edges carry relation pills; stale ones vanish
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.wait_for("[...document.querySelectorAll('.ndstg-pill-interact')].length > 0")
    pill_texts = chrome_page.eval("[...document.querySelectorAll('.ndstg-pill-interact text')]"
                                  ".map((x) => x.textContent)")
    live_rels = chrome_page.eval("""
      (() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
        return W.ndstgVisible(d, 10).edges.filter((e) => !e.faded && e.edge.edge_category === 'entity_interaction')
          .map((e) => e.state.relation_type); })()""")
    assert set(pill_texts) <= set(live_rels) and len(pill_texts) >= 1
    belong_pills = chrome_page.eval("[...document.querySelectorAll('.ndstg-pill-belong text')]"
                                    ".map((x) => x.textContent)")
    assert belong_pills, "focus belonging pill expected at tick 10"
    # rail playhead at tick 11 sits at 100%; other columns' heads hidden
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '11'; "
                     "r.dispatchEvent(new Event('input')); })()")
    assert "Tick 11/20" in chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    assert chrome_page.eval("document.querySelector('.ndstg-rail-col.on .ndstg-rail-head')"
                            ".style.left") == "100%"
    heads = chrome_page.eval("[...document.querySelectorAll('.ndstg-rail-head')]"
                             ".filter((h) => h.style.display !== 'none').length")
    assert heads == 1
    col = chrome_page.eval("""(() => { const c = document.querySelector('.ndstg-rail-col[data-scene=SC_0006]');
      return {top: c.querySelector('.ndstg-rail-top').textContent,
        range: c.querySelector('.ndstg-rail-range').textContent,
        title: c.querySelector('.ndstg-rail-title').textContent,
        loc: c.querySelector('.ndstg-rail-loc').textContent}; })()""")
    assert col["range"] == "T10-11" and "殡仪馆茶水间" in col["loc"]
    # particle chip click opens that entity's detail
    chrome_page.eval("[...document.querySelectorAll('.ndstg-part-chip')]"
                                            ".find(c => c.dataset.id === 'ENT_QINGLING').click()")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    chip_label = chrome_page.eval("[...document.querySelectorAll('.ndstg-part-chip')]"
                                  ".find(c => c.dataset.id === 'ENT_QINGLING').textContent")
    assert chip_label == "青灵"
    assert "青灵" in chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    chrome_page.eval("document.querySelector('.ndstg-detail')"
                     ".dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail').hidden")
    # pan/zoom postconditions: Fit brings the frame inside the svg; +/− change scale
    def viewport():
        return chrome_page.eval("""(() => { const m = document.querySelector('.ndstg-viewport')
          .getAttribute('transform').match(/-?[0-9.]+/g).map(Number);
          const fr = document.querySelector('.ndstg-frame-rect').getBoundingClientRect();
          const sv = document.querySelector('.ndstg-svg').getBoundingClientRect();
          return {k: m[2], x: m[0], y: m[1],
            frameInSvg: fr.left >= sv.left - 1 && fr.right <= sv.right + 1
              && fr.top >= sv.top - 1 && fr.bottom <= sv.bottom + 1}; })()""")
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')].find(b => b.textContent === 'Fit').click()")
    v_fit = viewport()
    assert v_fit["frameInSvg"] is True
    assert 40 <= round(v_fit["k"] * 100) <= 200
    chrome_page.eval("document.querySelector('.ndstg-zoomctl .btn:nth-child(3)').click()")
    assert viewport()["k"] > v_fit["k"]                        # '+' zooms in (or clamps at 200%)
    chrome_page.eval("document.querySelector('.ndstg-zoomctl .btn:nth-child(1)').click()")
    assert viewport()["k"] < v_fit["k"] * 1.25                 # '−' zooms back out below the '+' level
    # real-pointer drag on empty canvas pans (translation follows)
    before = viewport()
    chrome_page.eval("freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("!document.querySelector('#drawer').hidden"
                     " && document.querySelector('.ndstg-svg').getBoundingClientRect().width > 0", timeout=10)
    pt = chrome_page.eval("""(() => { const svg = [...document.querySelectorAll('.ndstg-svg')]
        .find((s) => s.getBoundingClientRect().width > 0);
      if (!svg) return null;
      const r = svg.getBoundingClientRect();
      for (const fx of [0.06, 0.5, 0.94]) for (const fy of [0.06, 0.5, 0.94]) {
        const x = r.left + r.width * fx, y = r.top + r.height * fy;
        const hit = document.elementFromPoint(x, y);
        let n = hit, inside = false;
        while (n) { if (n === svg) { inside = true; break; } n = n.parentElement; }
        if (inside && !hit.closest?.('.ndstg-node, .ndstg-hit, .ndstg-zoomctl')) return [x, y];
      } return null; })()""")
    assert pt, "empty canvas point inside the svg for pan drag"
    chrome_page.call("Input.dispatchMouseEvent",
                     {"type": "mousePressed", "x": pt[0], "y": pt[1], "button": "left", "clickCount": 1})
    for step in (0.33, 0.66, 1.0):
        chrome_page.call("Input.dispatchMouseEvent",
                         {"type": "mouseMoved", "x": pt[0] - 60 * step, "y": pt[1] - 30 * step,
                          "button": "left"})
    chrome_page.call("Input.dispatchMouseEvent",
                     {"type": "mouseReleased", "x": pt[0] - 60, "y": pt[1] - 30,
                      "button": "left", "clickCount": 1})
    after = viewport()
    assert after["x"] < before["x"] - 5 and after["y"] < before["y"] - 5
    # wheel zoom around the pointer changes scale; repeated +/- clamps at 0.4/2.0
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                     ".find(b => b.textContent === 'Fit').click()")
    k0 = viewport()["k"]
    chrome_page.eval("""(() => { const r = document.querySelector('.ndstg-svg').getBoundingClientRect();
      document.querySelector('.ndstg-svg').dispatchEvent(new WheelEvent('wheel',
        {bubbles: true, cancelable: true, clientX: r.left + r.width / 2,
         clientY: r.top + r.height / 2, deltaY: -120})); })()""")
    assert viewport()["k"] > k0
    for _ in range(8):
        chrome_page.eval("document.querySelector('.ndstg-zoomctl .btn:nth-child(3)').click()")
    assert viewport()["k"] == 2.0
    assert chrome_page.eval("document.querySelector('.ndstg-svg').classList.contains('zoom-low')") is False
    for _ in range(10):
        chrome_page.eval("document.querySelector('.ndstg-zoomctl .btn:nth-child(1)').click()")
    assert viewport()["k"] == 0.4
    assert chrome_page.eval("document.querySelector('.ndstg-svg').classList.contains('zoom-low')") is True
    # playback: advances over multiple ticks, wrap-at-end no-op at last scene, restart stops play
    chrome_page.eval("document.querySelector('.ndstg-restart').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 1/20')")
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 3/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-play').getAttribute('aria-pressed')") == "true"
    chrome_page.eval("document.querySelector('.ndstg-restart').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 1/20')")
    assert chrome_page.eval("document.querySelector('.ndstg-play').getAttribute('aria-pressed')") == "false"
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0012]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 19/20')")
    chrome_page.eval("document.querySelector('.ndstg-next').click()")
    assert "Tick 19/20" in chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    # prev from SC_0012 jumps to SC_0011 start; under SC_0006, prev/next step scenes
    chrome_page.eval("document.querySelector('.ndstg-prev').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 18/20')")
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.eval("document.querySelector('.ndstg-prev').click()")
    scene_prev = chrome_page.eval("document.querySelector('.ndstg-readout').textContent")
    assert "Tick " in scene_prev and "Tick 10/20" not in scene_prev
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0012]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 19/20')")
    # play at the bound end wraps to the scene start then stops at its last tick
    chrome_page.eval("document.querySelector('.ndstg-play').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-play').getAttribute('aria-pressed') === 'false'")
    assert "Tick 20/20" in chrome_page.eval("document.querySelector('.ndstg-readout').textContent")

    # 高阳 detail at tick 5 (spec tick): rail to SC_0002 (start 3), drag to 5
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0002]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 3/20')")
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '5'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 5/20')")
    chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]')"
                     ".dispatchEvent(new MouseEvent('click', {bubbles:true}))")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    detail = chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    assert "高阳" in detail and "觉醒者" in detail
    assert "幸运" in detail or "六角星" in detail            # system-activation summary
    assert "阳阳" in detail                                  # alias
    assert "李薇薇" in detail and "袭击" in detail          # relation present at tick 5
    luck_pair = chrome_page.eval("""(() => { const dts = [...document.querySelectorAll('.ndstg-kv dt')];
      const i = dts.findIndex((d) => d.textContent === 'luck_points');
      return i >= 0 ? dts[i].nextElementSibling?.textContent : null; })()""")
    assert luck_pair == "3"                                     # exact luck_points field at tick 5
    assert not chrome_page.eval("Boolean(document.querySelector('.preview-frame, .file-row'))")
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-svg'))")
    # Esc closes detail
    chrome_page.eval("document.querySelector('.ndstg-detail')"
                     ".dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail').hidden")
    # keyboard Enter on a node + focusability; collapsed list row click opens detail
    assert chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_PATIENT]')"
                            ".getAttribute('tabindex')") == "0"
    chrome_page.eval("""
      (() => { const n = document.querySelector('.ndstg-node[data-id=ENT_PATIENT]');
        n.focus();
        n.dispatchEvent(new KeyboardEvent('keydown', {key:'Enter', bubbles:true})); })()""")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    pat = chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    assert "精神病人" in pat and "已击毙" in pat and "generic.epistemic" in pat
    chrome_page.eval("document.querySelector('.ndstg-detail')"
                     ".dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail').hidden")
    assert chrome_page.eval("document.querySelector('.ndstg-listwrap').open") is False
    chrome_page.eval("if (document.querySelector('#drawer').hidden) freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("document.querySelector('.ndstg-svg').getBoundingClientRect().width > 0", timeout=10)
    chrome_page.eval("document.querySelector('.ndstg-list-summary')?.scrollIntoView({block:'center'})")
    ui_click(chrome_page, ".ndstg-list-summary")
    # spatial edge: click on its hit path opens the target location (the arc midpoint
    # now sits under the bridge focus cluster/pill, so dispatch on the hit element)
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0011]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 18/20')")
    chrome_page.wait_for("[...document.querySelectorAll('.ndstg-edge-spatial')]"
                        ".some((l) => l.style.display !== 'none')")
    assert chrome_page.eval("[...document.querySelectorAll('.ndstg-edge-spatial.hot')].length") >= 1
    chrome_page.eval("document.querySelector('.ndstg-hit[data-edge=EDGE_SPATIAL_002]')"
                     ".dispatchEvent(new MouseEvent('click', {bubbles: true}))")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    assert "青扬大桥东桥头" in chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    chrome_page.eval("document.querySelector('.ndstg-detail')"
                     ".dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail').hidden")
    # long spatial arc pill shows relative_direction; stale pills vanish on tick change
    chrome_page.wait_for("[...document.querySelectorAll('.ndstg-pill-spatial text')].length > 0")
    spatial_pill = chrome_page.eval("[...document.querySelectorAll('.ndstg-pill-spatial text')]"
                                    ".map((x) => x.textContent)")
    live_spatial = chrome_page.eval("""
      (() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
        const L = W.ndstgClusterLayout(d, 18);
        const want = [];
        for (const e of d.edges.filter((x) => x.edge_category === 'spatial_topology')) {
          const st = W.ndstgEdgeAt(e, 18);
          const rd = st && st.spatial_relation && st.spatial_relation.relative_direction;
          const A = L.get(e.source_id), B = L.get(e.target_id);
          if (st && rd && A && B && Math.hypot(B.x - A.x, B.y - A.y) > 180) want.push(rd);
        }
        return want; })()""")
    assert set(spatial_pill) == set(live_spatial) and live_spatial
    chrome_page.eval("document.querySelector('.ndstg-restart').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 1/20')")
    chrome_page.wait_for("document.querySelectorAll('.ndstg-pill-spatial').length === 0")
    assert chrome_page.eval("[...document.querySelectorAll('.ndstg-pill-interact')]"
                            ".filter((g) => g.style.display !== 'none').length") == 0
    # focusing a node shows its interaction relation pill (focus trigger, same path as hover)
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]').focus()")
    chrome_page.wait_for("[...document.querySelectorAll('.ndstg-pill-interact text')].length > 0")
    # Space key on a focused node opens detail (same path as Enter)
    chrome_page.eval("if (document.querySelector('#drawer').hidden) freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("document.querySelector('.ndstg-svg').getBoundingClientRect().width > 0", timeout=10)
    chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]').focus()")
    focused = chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]')"
                               " === document.activeElement")
    if not focused:
        chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]')"
                         ".setAttribute('tabindex', '0')")
        chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]').focus()")
        focused = chrome_page.eval("document.querySelector('.ndstg-node[data-id=ENT_GAOYANG]')"
                                   " === document.activeElement")
    assert focused, "node must hold focus before Space activation"
    chrome_page.call("Input.dispatchKeyEvent",
                     {"type": "keyDown", "key": " ", "code": "Space",
                      "windowsVirtualKeyCode": 32, "text": " "})
    chrome_page.call("Input.dispatchKeyEvent",
                     {"type": "keyUp", "key": " ", "code": "Space",
                      "windowsVirtualKeyCode": 32})
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden", timeout=5)
    assert "高阳" in chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    chrome_page.eval("document.querySelector('.ndstg-detail')"
                     ".dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true}))")
    chrome_page.wait_for("document.querySelector('.ndstg-detail').hidden")
    chrome_page.eval("if (document.querySelector('#drawer').hidden) freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("document.querySelector('.ndstg-svg').getBoundingClientRect().width > 0", timeout=10)
    chrome_page.eval("document.querySelector('.ndstg-rail-col[data-scene=SC_0006]').click()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                     ".find(b => b.textContent === 'Fit').click()")
    chrome_page.eval("document.querySelector('.ndstg-svg').scrollIntoView({block: 'center'})")
    review_screenshots(chrome_page, "ndstg-atlas")
    chrome_page.eval("document.querySelector('.ndstg-row[data-id=ENT_QINGLING]').click()")
    chrome_page.wait_for("!document.querySelector('.ndstg-detail').hidden")
    assert "青灵" in chrome_page.eval("document.querySelector('.ndstg-detail-body').textContent")
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_atlas_focus_membership_quiet_labels_and_title_order(client, chrome_page):
    """Tightened focus membership + quiet carried labels + frame paint order (layout fix).

    At the crowded ticks the visible focus pills must be pairwise disjoint at fit zoom with
    the EXACT tightened member set in the DOM (deleting the .focus toggle must fail), the
    frame title must paint above every node and intersect none, a carried non-participant
    must hide its name AT FIT (not only under zoom-low) yet reveal on hover/selection/focus,
    a carried participant (tick-20 control) keeps its pill name, background anchors dim,
    and the zoom row hints hidden labels. Cross-place participants sit outside the frame.
    """
    sid = create(client)
    start(chrome_page, client, sid)
    chrome_page.eval("freehandWorkbench.open('atlas')")
    chrome_page.wait_for("Boolean(document.querySelector('.ndstg-svg'))"
                         " && document.querySelector('.ndstg-svg').getBoundingClientRect().width > 0",
                         timeout=10)
    for tick in (12, 19, 20):
        chrome_page.eval(f"(() => {{ const r = document.querySelector('.ndstg-range'); r.value = '{tick}'; "
                         "r.dispatchEvent(new Event('input')); })()")
        chrome_page.wait_for(f"document.querySelector('.ndstg-readout').textContent.includes('Tick {tick}/20')")
        # wait for the 300ms migration transition to SETTLE (poll, not a fixed sleep):
        # two consecutive identical transform snapshots mean the layout is at rest.
        chrome_page.wait_for("""(() => { const gs = [...document.querySelectorAll('.ndstg-node.focus')];
          if (!gs.length) return false;
          const cur = gs.map((g) => { const r = g.getBoundingClientRect();
            return r.x.toFixed(1) + ',' + r.y.toFixed(1); }).join('|');
          if (window.__lastTf === cur) return true;
          window.__lastTf = cur; return false; })()""", timeout=10)
        chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                         ".find(b => b.textContent === 'Fit').click()")
        bad = chrome_page.eval("""(() => { const all = [...document.querySelectorAll('.ndstg-node')]
            .filter((g) => g.style.display !== 'none');
          const nodes = all.filter((g) => g.classList.contains('focus'));
          const rects = nodes.map((g) => ({id: g.dataset.id,
            r: g.querySelector('.ndstg-shape').getBoundingClientRect()}));
          let hit = null;
          for (let i = 0; i < rects.length && !hit; i++) for (let j = i + 1; j < rects.length; j++) {
            const a = rects[i].r, b = rects[j].r;
            if (a.left < b.right && b.left < a.right && a.top < b.bottom && b.top < a.bottom)
              hit = [rects[i].id, rects[j].id];
          }
          const svg = document.querySelector('.ndstg-svg').getBoundingClientRect();
          const vp = document.querySelector('.ndstg-viewport').getAttribute('transform');
          const m = /translate\\(([-\\d.]+),([-\\d.]+)\\) scale\\(([-\\d.]+)\\)/.exec(vp);
          const kv = Number(m[3]);
          const clipped = rects.filter(({r}) => (r.left - svg.left) / kv < -0.5
            || (r.right - svg.left) / kv > 880.5 || (r.top - svg.top) / kv < -0.5
            || (r.bottom - svg.top) / kv > 560.5).map(({id}) => id);
          const title = document.querySelector('.ndstg-frame-title').getBoundingClientRect();
          const covered = all.filter((g) => { const r = g.querySelector('.ndstg-shape')?.getBoundingClientRect();
            return r && !g.querySelector('.ndstg-anchor-card')
              && r.left < title.right && title.left < r.right
              && r.top < title.bottom && title.top < r.bottom; }).map((g) => g.dataset.id);
          const coveredAnchors = all.filter((g) => { const r = g.querySelector('.ndstg-shape')?.getBoundingClientRect();
            return r && g.querySelector('.ndstg-anchor-card')
              && r.left < title.right && title.left < r.right
              && r.top < title.bottom && title.top < r.bottom; }).map((g) => g.dataset.id);
          const kids = [...document.querySelector('.ndstg-viewport').children];
          const frameIdx = kids.findIndex((c) => c.classList.contains('ndstg-frame'));
          const nodeIdxs = kids.map((c, i) => c.classList.contains('ndstg-node') ? i : -1)
            .filter((i) => i >= 0);
          return {hit, clipped, covered, coveredAnchors, frameAfterAllNodes: nodeIdxs.every((i) => frameIdx > i),
            strip: Boolean(document.querySelector('.ndstg-frame-strip')),
            members: nodes.map((g) => g.dataset.id).sort()}; })()""")
        assert bad["hit"] is None, (tick, bad)
        assert bad["clipped"] == [], (tick, bad)
        assert bad["covered"] == [], (tick, bad)
        assert bad["frameAfterAllNodes"] is True and bad["strip"] is True, (tick, bad)
        exp = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
          const L = W.ndstgClusterLayout(d, """ + str(tick) + """);
          return W.ndstgFocusBox(d, """ + str(tick) + """, L).members.slice().sort(); })()""")
        assert bad["members"] == exp, (tick, bad["members"], exp)   # DOM matches predicate exactly
    # tick-12 golden pin (shipped scene SC_0007, primary PARK)
    m12 = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
      return W.ndstgFocusBox(d, 12, W.ndstgClusterLayout(d, 12)).members.slice().sort(); })()""")
    assert m12 == ["ENT_GAOYANG", "ENT_HUANGQI", "ENT_QINGLING", "LOC_PARK"], m12
    # tightened membership + cross-place placement at the funeral tick: the two
    # hall-anchored participants render OUTSIDE the frame at the hall anchor.
    chrome_page.eval("""(() => { const r = document.querySelector('.ndstg-range'); r.value = '10';
      r.dispatchEvent(new Event('input')); })()""")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    cross = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
      const L = W.ndstgClusterLayout(d, 10);
      const box = W.ndstgFocusBox(d, 10, L);
      const out = {};
      for (const id of ['ENT_TEACHER', 'ENT_LI_PARENTS']) {
        const p = L.get(id);
        out[id] = {anchor: p?.anchorId, focus: !!p?.focus,
          inside: box && p.x > box.x && p.x < box.x + box.w && p.y > box.y && p.y < box.y + box.h};
      }
      out.members = box.members.slice().sort();
      return out; })()""")
    assert cross["members"] == ["ENT_GAOYANG", "ENT_HUANGQI", "ENT_QINGLING", "LOC_FUNERAL_TEAROOM"]
    for cid in ("ENT_TEACHER", "ENT_LI_PARENTS"):
        assert cross[cid]["inside"] is False and cross[cid]["focus"] is False, (cid, cross)
        assert cross[cid]["anchor"] == "LOC_HALL", (cid, cross)
    # belonging edge connects the cross-place participant to its own anchor (hall)
    belong = chrome_page.eval("""(() => { const e = document.querySelector(
        '.ndstg-hit[data-edge="belong:ENT_TEACHER"]');
      return e && e.style.display !== 'none' ? e.getAttribute('d') : null; })()""")
    assert belong, "belonging edge path present for the cross-place participant"
    # QUIET AT FIT (item T2): tick 10 after Fit must NOT be zoom-low, yet a carried
    # non-participant's name is display:none via .quiet (isFitView branch, not k<0.75).
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '10'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                     ".find(b => b.textContent === 'Fit').click()")
    fitq = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
      const scene = W.ndstgSceneAt(d, 10);
      const q = d.entities.find((e) => {
        if (e.entity_type !== 'character') return false;
        const st = W.ndstgStateAt(e, 10);
        return st && st.tick !== 10 && 10 <= (e.lifespan_ticks?.[1] ?? Infinity)
          && !(scene.participant_ids || []).includes(e.entity_id); });
      const g = q && document.querySelector(`.ndstg-node[data-id="${q.entity_id}"]`);
      const nm = g && g.querySelector('.ndstg-pill-name, .ndstg-label');
      const hint = document.querySelector('.ndstg-quiet-hint');
      return {id: q?.entity_id, quietClass: g?.classList.contains('quiet'),
        display: nm ? getComputedStyle(nm).display : 'none',
        zoomLow: document.querySelector('.ndstg-svg').classList.contains('zoom-low'),
        hintHidden: hint?.hidden, hintText: hint?.textContent}; })()""")
    assert fitq["id"] and fitq["quietClass"] is True and fitq["display"] == "none", fitq
    assert fitq["zoomLow"] is False, fitq          # fit k > 0.75 here: isFitView is the branch
    assert fitq["hintHidden"] is False and "hidden" in fitq["hintText"], fitq
    # reveal paths: :focus-within (keyboard focus) and .selected both show the name
    chrome_page.eval(f"document.querySelector('.ndstg-node[data-id={fitq['id']}]').focus()")
    st1 = chrome_page.eval(f"""(() => {{ const nm = document.querySelector(
      '.ndstg-node[data-id="{fitq['id']}"] .ndstg-pill-name, '
      + '.ndstg-node[data-id="{fitq['id']}"] .ndstg-label');
      return nm ? getComputedStyle(nm).display : 'missing'; }})()""")
    assert st1 == "block", (fitq, st1)
    chrome_page.eval("document.activeElement?.blur()")
    chrome_page.eval(f"document.querySelector('.ndstg-node[data-id={fitq['id']}]')"
                     ".classList.add('selected')")
    st2 = chrome_page.eval(f"""(() => {{ const nm = document.querySelector(
      '.ndstg-node[data-id="{fitq['id']}"] .ndstg-pill-name, '
      + '.ndstg-node[data-id="{fitq['id']}"] .ndstg-label');
      return nm ? getComputedStyle(nm).display : 'missing'; }})()""")
    assert st2 == "block", (fitq, st2)
    chrome_page.eval(f"document.querySelector('.ndstg-node[data-id={fitq['id']}]')"
                     ".classList.remove('selected')")
    # CARRIED-PARTICIPANT CONTROL (T3): at tick 11 ENT_GAOYANG is a scene
    # participant whose current state predates the cursor (state tick 10) — carried
    # but never quiet, pill name visible at fit. (Tick 20 has no carried participant
    # in shipped data: all hold tick-20 states or are past lifespan.)
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '11'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 11/20')")
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                     ".find(b => b.textContent === 'Fit').click()")
    ctrl = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
      const st = W.ndstgStateAt(d.entities.find((e) => e.entity_id === 'ENT_GAOYANG'), 11);
      const g = document.querySelector('.ndstg-node[data-id="ENT_GAOYANG"]');
      const nm = g && g.querySelector('.ndstg-pill-name');
      const hint = document.querySelector('.ndstg-quiet-hint');
      return {stateTick: st?.tick, quietClass: g?.classList.contains('quiet'),
        carried: g?.classList.contains('carried'),
        display: nm ? getComputedStyle(nm).display : 'none',
        hintHidden: hint?.hidden}; })()""")
    assert ctrl["stateTick"] == 10 and ctrl["carried"] is True, ctrl
    assert ctrl["quietClass"] is False and ctrl["display"] == "block", ctrl
    # ANCHOR DIM (T7): a background anchor dims at fit; primary does not; focus reveals.
    dims = chrome_page.eval("""(() => { const d = window.freehandNdstgDemo, W = window.freehandWorkbench;
      const primary = W.ndstgSceneAt(d, 11).primary_location_id;
      const out = {_primary: primary};
      for (const g of document.querySelectorAll('.ndstg-node')) {
        if (g.style.display === 'none') continue;
        if (g.querySelector('.ndstg-anchor-card'))
          out[g.dataset.id] = g.classList.contains('anchor-dim'); }
      return out; })()""")
    assert dims.get(dims["_primary"]) is False, dims         # primary anchor undimmed
    assert any(v is True for k, v in dims.items() if k != dims["_primary"]), dims
    chrome_page.eval("document.querySelector('.ndstg-node[data-id=LOC_NIGHT_ROAD]').focus()")
    op = chrome_page.eval("""(() => { const card = document.querySelector(
      '.ndstg-node[data-id="LOC_NIGHT_ROAD"] .ndstg-anchor-card');
      return card ? getComputedStyle(card).opacity : 'none'; })()""")
    assert op == "1", op                                     # :focus-within restore
    # WHEEL redraws (item 10): a wheel zoom must refresh quiet classes without buttons.
    chrome_page.eval("(() => { const r = document.querySelector('.ndstg-range'); r.value = '10'; "
                     "r.dispatchEvent(new Event('input')); })()")
    chrome_page.wait_for("document.querySelector('.ndstg-readout').textContent.includes('Tick 10/20')")
    chrome_page.eval("[...document.querySelectorAll('.ndstg-zoomctl .btn')]"
                     ".find(b => b.textContent === 'Fit').click()")
    wk = chrome_page.eval("""(() => { const fig = document.querySelector('.ndstg-svg');
      const r = fig.getBoundingClientRect();
      // repeated wheel-out events drive k below 0.75; quiet classes can only appear
      // if the wheel handler redraws (applyView alone leaves stale classes)
      for (let i = 0; i < 12; i++)
        fig.dispatchEvent(new WheelEvent('wheel', {deltaY: 400, bubbles: true,
          cancelable: true, clientX: r.left + r.width / 2, clientY: r.top + r.height / 2}));
      const g = document.querySelector('.ndstg-node.quiet');
      return {anyQuiet: !!g, zoomLow: fig.classList.contains('zoom-low')}; })()""")
    assert wk["anyQuiet"] is True and wk["zoomLow"] is True, wk
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_atlas_opens_with_no_session(client, chrome_page):
    chrome_page.navigate(server.address(client.httpd, client.hub))
    chrome_page.wait_for("Boolean(window.freehandWorkbench)")
    chrome_page.eval("freehandPanels.openPanel('atlas')")
    chrome_page.wait_for("document.querySelectorAll('.ndstg-node').length === 49")
    assert chrome_page.eval("document.querySelectorAll('.ndstg-svg').length") == 1
    assert not chrome_page.exceptions


def test_atlas_missing_demo_data_shows_diagnostic(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    chrome_page.eval("window.__savedDemo = window.freehandNdstgDemo; delete window.freehandNdstgDemo;")
    chrome_page.eval("freehandWorkbench.open('atlas')")
    chrome_page.wait_for("Boolean(document.querySelector('.ndstg-empty'))")
    assert "did not load" in chrome_page.eval("document.querySelector('.ndstg-empty').textContent") \
        or "未能加载" in chrome_page.eval("document.querySelector('.ndstg-empty').textContent")
    assert chrome_page.eval("Boolean(document.querySelector('.ndstg-reload'))")
    chrome_page.eval("window.freehandNdstgDemo = window.__savedDemo;")
    assert not chrome_page.exceptions


def test_port_change_restores_text_attachments_preferences_and_session(client, chrome_page, tmp_path):
    sid = create(client, True)
    start(chrome_page, client, sid)
    chrome_page.eval("setInput('draft across a new port'); keepDraft(); "
                     "attach([new File(['attachment contents'], 'notes.txt', {type:'text/plain'})]); "
                     "keep('freehand.sideWidth', 333)")
    chrome_page.wait_for("view.files.length === 1")
    chrome_page.eval("saveDrafts(); freehandStorage.flush()")
    assert not chrome_page.eval("freehandStorage.error")
    second = Client(tmp_path / "second-server")
    try:
        chrome_page.navigate(server.address(second.httpd, second.hub))
        chrome_page.wait_for(f"view.session === {json.dumps(sid)} && input.value === 'draft across a new port'")
        assert chrome_page.eval("view.files[0].text") == "attachment contents"
        assert chrome_page.eval("recall('freehand.sideWidth', 0)") == 333
        assert not chrome_page.exceptions
    finally:
        second.close()


def test_terminal_does_not_send_model_messages_and_appearance_survives_reload(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    # the terminal drawer under the conversation opens with a shell running in it
    chrome_page.eval("freehandWorkbench.open('terminal')")
    chrome_page.wait_for("Boolean(document.querySelector('.term-tab')) && !document.querySelector('.termdock').hidden")
    chrome_page.eval("document.querySelector('.term-input').dispatchEvent(new ClipboardEvent('paste', "
                     "{clipboardData: new DataTransfer(), bubbles:true}))")
    # Exercise the actual terminal input API and the browser's output renderer.
    wait_until(lambda: client.hub.workbench.terminals, what="a terminal")
    term = next(iter(client.hub.workbench.terminals.values()))
    term.write("printf 'browser-%s\\n' terminal\n")
    chrome_page.wait_for("document.querySelector('.terminal-screen').textContent.includes('browser-terminal')")
    # appearance is a page of the one settings window
    chrome_page.eval("freehandWorkbench.open('appearance')")
    chrome_page.wait_for("Boolean(document.querySelector('dialog.settings select[aria-label=Language]'))")
    chrome_page.eval("(() => { const s = document.querySelector('dialog.settings select[aria-label=Language]'); "
                     "s.value='zh'; "
                     "s.dispatchEvent(new Event('change')); })()")
    assert chrome_page.eval("document.documentElement.lang") == "zh-CN"
    chrome_page.wait_for("$('settings').textContent === '设置'")
    chrome_page.eval("freehandStorage.flush()")
    chrome_page.navigate(server.address(client.httpd, client.hub))
    chrome_page.wait_for("document.documentElement.lang === 'zh-CN'")
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_preview_uses_different_cookie_host_and_blocks_service_origin(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    chrome_page.eval("freehandWorkbench.open('preview')")
    # nothing opened yet: the panel says how to get a page, instead of an empty frame
    chrome_page.wait_for("Boolean(document.querySelector('.preview-stage .panel-empty'))")
    chrome_page.eval("document.querySelector('.preview-address').value='http://127.0.0.1:49199'; "
                     "document.querySelector('.preview-bar').requestSubmit()")
    assert chrome_page.eval("new URL(document.querySelector('.dev-preview').src).hostname") == "localhost"
    chrome_page.eval("document.querySelector('.preview-address').value=location.origin; "
                     "document.querySelector('.preview-bar [aria-label=\"Load again\"]').click()")
    chrome_page.wait_for("document.querySelector('.preview-problem').textContent.includes('different local')")
    assert "49199" in chrome_page.eval("document.querySelector('.dev-preview').src")
    sandbox = chrome_page.eval("document.querySelector('.dev-preview').getAttribute('sandbox')")
    assert "allow-top-navigation" not in sandbox


def test_native_and_page_search_use_the_same_switcher():
    source = (Path(server.__file__).parent / "web" / "app.js").read_text()
    native = source[source.index('desktop.onCommand((name, value)'):]
    assert 'else if (name === "find") commandPalette();' in native


def test_remapped_shortcut_replaces_default_and_handles_document_events(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    chrome_page.eval("keep('freehand.keybindings',{switcher:'Alt+9'}); "
                     "document.dispatchEvent(new KeyboardEvent('keydown',"
                     "{key:'k',code:'KeyK',metaKey:true,bubbles:true}))")
    assert not chrome_page.eval("dialog.open")
    chrome_page.eval("document.dispatchEvent(new KeyboardEvent('keydown',"
                     "{key:'9',code:'Digit9',altKey:true,bubbles:true}))")
    chrome_page.wait_for("dialog.open && Boolean(dialog.querySelector('.palette-search'))")
    assert not chrome_page.exceptions


def test_sidebar_refresh_keeps_keyboard_focus(client, chrome_page):
    from test_no_project import record
    sid = create(client)
    record(client.hub.controller(sid).dir, "Keyboard navigation", 1)
    start(chrome_page, client, sid)
    chrome_page.eval("document.querySelector('#sessions .row').focus(); drawSessions()")
    assert chrome_page.eval("document.activeElement.matches('#sessions .row')")


def test_delayed_stream_greeting_does_not_steal_workbench_focus(client, chrome_page):
    first, second = create(client), create(client)
    start(chrome_page, client, first)
    chrome_page.eval("window.originalEvents = EventSource; window.delayedStreams = []; "
                     "window.EventSource = class {constructor() {delayedStreams.push(this)} close() {}}; "
                     f"window.opening = openSession({json.dumps(second)}); void 0")
    chrome_page.wait_for("delayedStreams.length === 1")
    chrome_page.eval("document.querySelector('#inbox').focus(); "
                     "delayedStreams[0].onmessage({data:JSON.stringify({type:'hello',state:view.state})})")
    chrome_page.eval("opening")
    assert chrome_page.eval("document.activeElement.matches('#inbox')")
    chrome_page.eval("window.EventSource = originalEvents")


def test_overview_commits_shows_the_branch_and_settings_is_one_window(client, chrome_page):
    sid = create(client)
    cwd = client.hub.cwd
    git(cwd, "init", "-b", "main")
    for key, value in (("user.name", "Test"), ("user.email", "test@example.invalid"), ("commit.gpgsign", "false")):
        git(cwd, "config", key, value)
    (cwd / "a.txt").write_text("1\n")
    git(cwd, "add", ".")
    git(cwd, "commit", "-m", "initial")
    (cwd / "a.txt").write_text("2\n")
    start(chrome_page, client, sid)
    # No remote: overview offers a commit with a message started from the files it touches.
    chrome_page.eval("freehandPanels.refresh({pr:false});")
    chrome_page.eval("document.querySelector('.workspace-menu').click()")
    chrome_page.wait_for("document.querySelector('.git-action')?.textContent.trim() === 'Commit'")
    assert "main" in chrome_page.eval("document.querySelector('#composer .chip.branch').textContent")
    chrome_page.eval("void document.querySelector('.git-action').click()")
    chrome_page.wait_for("document.querySelector('#dialog').open "
                         "&& document.querySelector('#dialog input')?.value === 'Update a.txt'")
    chrome_page.eval("document.querySelector('#dialog form').requestSubmit()")
    # Polling the assertion must not refresh/lock the index while the app is committing.
    wait_until(lambda: git(cwd, "--no-optional-locks", "status", "--porcelain") == "", what="the commit")
    assert git(cwd, "log", "-1", "--format=%s").strip() == "Update a.txt"
    # the side panel's tabs
    chrome_page.eval("freehandPanels.openPanel('git')")
    chrome_page.wait_for("[...document.querySelectorAll('.drawer-tabs button')].map((b) => b.textContent).join() "
                         "=== 'Changes,Files,Git,Preview,Spacetime Atlas'")
    # the workbench's pages are in the settings window, and a question it asks opens over it
    chrome_page.eval("void openSettings('trash')")
    chrome_page.wait_for("Boolean(document.querySelector('dialog.settings .workbench[data-section=trash]'))")
    tabs = chrome_page.eval("[...document.querySelectorAll('dialog.settings nav button')].map((b) => b.textContent)")
    assert {"Appearance", "Shortcuts", "Usage", "Workspaces", "Trash", "About"} <= set(tabs)
    assert "Advanced" not in tabs                     # each connection has its own Advanced settings instead
    chrome_page.eval("void confirmDialog('Sure?', 'Nothing happens.', 'Yes')")
    chrome_page.wait_for("Boolean(document.querySelector('dialog.stacked[open]')) && $('dialog').open")
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_context_settings_are_opt_in_and_save_current_or_new_defaults(client, chrome_page):
    sid = create(client)
    start(chrome_page, client, sid)
    chrome_page.eval("void openSettings('context')")
    chrome_page.wait_for("Boolean(document.querySelector('.workbench[data-section=compaction] input'))")
    # a switch, off until the person turns it on; the thresholds show with it
    enabled = "document.querySelector('.workbench[data-section=compaction] .switch')"
    assert chrome_page.eval(enabled + ".getAttribute('aria-checked')") == "false"
    assert not chrome_page.eval("document.querySelector('[aria-label=\"Start at (tokens)\"]').checkVisibility()")
    chrome_page.eval(enabled + ".click(); "
                     "document.querySelector('[aria-label=\"Start at (tokens)\"]').value = '100000'; "
                     "[...document.querySelectorAll('.workbench button')].find(b => "
                     "b.textContent === 'Save').click()")
    chrome_page.wait_for("view.state.compaction?.enabled === true")
    assert client.hub.controller(sid).agent.cfg["compaction"]["threshold_tokens"] == 100000
    chrome_page.eval("const target = document.querySelector('.workbench[data-section=compaction] select'); "
                     "target.value = 'defaults'; target.dispatchEvent(new Event('change'))")
    # the new conversations' defaults are still off: saved as they are
    chrome_page.wait_for(enabled + ".getAttribute('aria-checked') === 'false'")
    chrome_page.eval("[...document.querySelectorAll('.workbench button')].find(b => "
                     "b.textContent === 'Save').click()")
    wait_until(lambda: session.read_settings().get("compaction", {}).get("enabled") is False,
               what="compaction defaults saved")
    assert client.hub.controller(sid).agent.cfg["compaction"]["enabled"]
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_a_commit_message_being_written_survives_staging_and_goes_once_committed(client, chrome_page):
    sid = create(client)
    cwd = client.hub.cwd
    git(cwd, "init", "-b", "main")
    git(cwd, "config", "user.email", "a@b.c")
    git(cwd, "config", "user.name", "A")
    (cwd / "notes.md").write_text("one\n")
    git(cwd, "add", ".")
    git(cwd, "commit", "-m", "initial")
    (cwd / "notes.md").write_text("two\n")
    start(chrome_page, client, sid)
    chrome_page.eval("freehandWorkbench.open('git')")
    chrome_page.wait_for("Boolean(document.querySelector('.git-files input[type=checkbox]'))")
    field = "[...document.querySelectorAll('.wb-field')].find(f => f.textContent.includes('Commit message'))"
    chrome_page.eval(f"(() => {{ const i = {field}.querySelector('input, textarea'); i.value = 'Say two'; "
                     "i.dispatchEvent(new Event('input')); })()")
    chrome_page.eval("document.querySelector('.git-files input[type=checkbox]').click()")
    chrome_page.eval("[...document.querySelectorAll('.workbench button')].find(b => b.textContent === 'Stage selected')"
                     ".click()")
    wait_until(lambda: git(cwd, "diff", "--cached", "--name-only").strip() == "notes.md", what="staged")
    # the panel is drawn again around the staged file, and what was written is still there
    chrome_page.wait_for("[...document.querySelectorAll('.git-files button')].some(b => b.textContent === 'Staged')")
    assert chrome_page.eval(f"{field}.querySelector('input, textarea').value") == "Say two"
    chrome_page.eval("[...document.querySelectorAll('.workbench button')].find(b => b.textContent === 'Commit staged')"
                     ".click()")
    chrome_page.wait_for("dialog.open")
    chrome_page.eval("[...document.querySelectorAll('#dialog button')].find(b => b.textContent === 'Commit').click()")
    wait_until(lambda: git(cwd, "log", "-1", "--format=%s").strip() == "Say two", what="the commit")
    chrome_page.eval("freehandWorkbench.open('git')")
    chrome_page.wait_for("document.querySelector('.git-content')?.textContent.includes('Working tree clean')")
    (cwd / "notes.md").write_text("three\n")
    chrome_page.eval("freehandWorkbench.open('git')")
    chrome_page.wait_for(f"Boolean({field})")
    assert chrome_page.eval(f"{field}.querySelector('input, textarea').value") == ""      # committed: let go
    assert not chrome_page.exceptions


def test_files_shows_its_folder_as_steps_and_keeps_it_when_a_file_is_opened_and_closed(client, chrome_page):
    sid = create(client)
    cwd = client.hub.cwd
    (cwd / "src").mkdir()
    (cwd / "src" / "app.js").write_text("export const one = 1;\n")
    start(chrome_page, client, sid)
    chrome_page.eval("freehandPanels.openPanel('files')")
    chrome_page.wait_for("Boolean(document.querySelector('#drawer .file-row'))")
    folder = "[...document.querySelectorAll('#drawer .file-row .file-name')].find(b => b.textContent.trim() === %s)"
    chrome_page.eval(f"{folder % json.dumps('src')}.click()")
    crumbs = "[...document.querySelectorAll('#drawer .crumb')].map(c => c.textContent).join('/')"
    chrome_page.wait_for(f"{crumbs}.endsWith('/src')")
    # the list's options are in its menu, not three pop-up menus above it
    assert chrome_page.eval("document.querySelectorAll('#drawer .workbench select').length") == 0
    chrome_page.eval(f"{folder % json.dumps('app.js')}.click()")
    chrome_page.wait_for("view.drawer === 'files' && !document.querySelector('.drawer-back').hidden")
    assert chrome_page.eval("document.querySelector('.drawer-tabs').hidden")
    chrome_page.eval("document.querySelector('.drawer-back').click()")
    # back in the folder the file was opened from
    chrome_page.wait_for(f"view.drawer === 'workbench' && {crumbs}.endsWith('/src')")
    chrome_page.eval("document.querySelector('#drawer .crumb').click()")
    chrome_page.wait_for("document.querySelectorAll('#drawer .crumb').length === 1")
    assert client.hub.controller(sid).agent.meta["model_calls"] == 0
    assert not chrome_page.exceptions


def test_activity_shows_what_runs_and_reviewing_folds_cards_away_with_undo(client, chrome_page):
    import time
    from test_no_project import record

    run, bad, done = (create(client, True) for _ in range(3))
    for sid, title in ((run, "Builds the site"), (bad, "Hit a limit"), (done, "Wrote the notes")):
        record(client.hub.controller(sid).dir, title, 1)
    client.hub.controller(bad).emit({"type": "turn_end", "status": "error", "summary": "Rate limit reached"})
    client.hub.controller(done).emit({"type": "turn_end", "status": "replied", "summary": ""})
    c = client.hub.controller(run)
    c.busy, c.asked_at = True, time.time() - 75
    c.emit({"type": "tool_start", "name": "bash", "args": {"command": "\nnpm test -- --watch=false\necho done"}})
    page = chrome_page
    start(page, client, run)                           # the open one counts as seen: not one of those
    page.eval(f"unmarkSeen({bad!r}, 0); unmarkSeen({done!r}, 0); drawSessions()")
    assert page.eval("$('inbox').querySelector('.badge').textContent") == "3"
    try:
        page.eval("freehandWorkbench.open('tasks')")
        page.wait_for("Boolean(document.querySelector('.act-card'))")
        # running: what it is doing now, and for how long
        assert page.eval("[...document.querySelectorAll('.act-card')].map(c => c.dataset.id)") == [run]
        assert page.eval("document.querySelector('.act-now.cmd code').textContent") == "npm test -- --watch=false"
        assert page.eval("/^1:1\\d$/.test(document.querySelector('.act-clock').textContent)")
        assert page.eval("document.querySelector('.act-dot').classList.contains('working')")
        # stopping is a small square button named for a screen reader, there while the row is pointed at
        assert page.eval("document.querySelector('.act-stop').getAttribute('aria-label')") == "Stop"
        page.call("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 1, "y": 1})
        page.wait_for("getComputedStyle(document.querySelector('.act-stop')).opacity === '0'")
        # a described step says what the conversation says, and keeps saying it while the model thinks after it
        c.emit({"type": "tool_start", "name": "bash", "args": {"command": "ls", "description": "List the brand icons"}})
        c.emit({"type": "tool_end", "name": "bash", "ok": True})
        c.emit({"type": "model_call"})
        page.wait_for("document.querySelector('.act-now').textContent === 'List the brand icons'")
        assert not page.eval("document.querySelector('.act-now').classList.contains('cmd')")
        counts = "Object.fromEntries([...document.querySelectorAll('.act-tabs button')].map(b => " \
                 "[b.dataset.filter, b.querySelector('.count').textContent]))"
        assert page.eval(counts) == {"running": "1", "failed": "1", "unread": "2", "all": ""}
        # failed: reviewed, the card folds away; Undo brings it back
        page.eval("document.querySelector('.act-tabs [data-filter=failed]').click()")
        page.wait_for(f"document.querySelector('.act-card')?.dataset.id === {bad!r}")
        assert page.eval("document.querySelector('.act-now.bad').textContent") == "Failed: Rate limit reached"
        page.eval("document.querySelector('.act-review').click()")
        assert page.eval("document.querySelector('.act-card').classList.contains('leaving')")
        page.wait_for("!document.querySelector('.act-card') && Boolean(document.querySelector('.act-empty'))")
        assert page.eval(counts)["failed"] == ""
        assert "Marked as reviewed" in page.eval("$('toasts').textContent")
        page.eval("[...document.querySelectorAll('#toasts button')].find(b => b.textContent === 'Undo').click()")
        page.wait_for(f"document.querySelector('.act-card:not(.leaving)')?.dataset.id === {bad!r}")
        # needs review: all at once
        page.eval("document.querySelector('.act-tabs [data-filter=unread]').click()")
        page.wait_for("document.querySelectorAll('.act-card').length === 2 && !document.querySelector('.act-all').hidden")
        page.eval("document.querySelector('.act-all').click()")
        page.wait_for("!document.querySelector('.act-card') && "
                      "document.querySelector('.act-empty h3')?.textContent === 'All caught up'")
        assert page.eval("$('inbox').querySelector('.badge').textContent") == "1"
        assert not page.exceptions
    finally:
        c.busy = False


def test_a_turn_says_what_it_is_doing():
    from freehand.control import doing

    now = doing({"type": "model_call"}, None)
    assert now == {"kind": "thinking"}
    now = doing({"type": "tool_start", "name": "bash", "args": {"command": "\n  make all\nmake test"}}, now)
    assert now == {"kind": "command", "text": "make all"}
    assert doing({"type": "tool_output"}, now) is now
    now = doing({"type": "text", "delta": "Done"}, doing({"type": "tool_end"}, now))
    assert doing({"type": "text", "delta": "."}, now) is now and now["kind"] == "writing"
    assert doing({"type": "tool_start", "name": "read_image", "args": {}}, now) == {"kind": "tool", "text": "read_image"}
    assert doing({"type": "turn_end", "status": "replied"}, now) is None
    # a described step: its description is what Activity says, and it stays while the model thinks after it,
    # as the conversation's own live line does
    step = {"type": "tool_start", "name": "bash", "args": {"command": "make", "description": "Build the site"}}
    now = doing(step, None)
    assert now == {"kind": "command", "text": "Build the site", "label": "Build the site"}
    now = doing({"type": "model_call"}, doing({"type": "tool_end"}, now))
    assert now == {"kind": "thinking", "label": "Build the site"}
    assert doing({"type": "turn_end"}, now) is None
