# Tasks

## 1. Pure helpers (workbench.js)

- [x] 1.1 Add `ndstgSceneChapters(project, scene)`: `scene.source_chapters`
  (numbers) authoritative, de-duplicated and sorted ascending, unknown numbers
  dropped; `chapter.scene_ids` membership fallback when absent. Node-tested.
- [x] 1.2 Add `ndstgChapterLabel(list, withTitles)`: single / contiguous-range /
  non-contiguous-list forms, bilingual via `tr()`, Chinese titles in both modes.
- [x] 1.3 Add `ndstgSpacetimeLabel(scene)`: top-level `spatially_unified` /
  `temporally_continuous`, three-state (true / false antonym / missing omitted).
- [x] 1.4 `ndstgFocusBox` gains `chapters` (all source chapters); `chapter`
  keeps the first. Export the three helpers on `window.freehandWorkbench`.

## 2. Panel surfaces (workbench.js + panels.css)

- [x] 2.1 Rail header: all source chapters (numbers-only label); range-row
  `title` carries the full label with titles; header clips in 132px columns.
- [x] 2.2 Focus-frame title: full chapter label (range + titles) from
  `box.chapters`.
- [x] 2.3 State block: meta gains chapter label + per-chapter ranges + unity
  markers; `factual_summary` becomes the main paragraph, tick summary drops
  to a `Tick N · …` secondary row (`.ndstg-state-tick`); no-scene fallback
  keeps the tick row.
- [x] 2.4 Skipped note cross-checks `source_chapters` vs `scene_ids` both
  directions; mismatches named with "source_chapters 为准".
- [x] 2.5 CSS: `.ndstg-rail-top` ellipsis; `.ndstg-state-tick` row. Mount
  order unchanged (transport + graph still first).

## 3. Tests (offline)

- [x] 3.1 `tests/test_ndstg_panel.py`: `test_shipped_scene_chapters_helper`
  (single/multi/mismatch-priority/fallback/missing/unity three-state, shipped
  code via Node); focus-box `chapters` assertion updated, `chapter` compat kept.
- [x] 3.2 `tests/test_web_workbench.py` NDSTG test: CH_0010 visible in rail +
  frame + meta (hard assertion), factual_summary scene-stable across ticks with
  tick row changing, unity antonyms (SC_0002/SC_0001), chapter-vs-scene ranges
  (SC_0006), rail title attribute, 132px no-overflow check, skipped-note
  mismatch note; tick-1 summary assertions moved to `.ndstg-state-tick`.

## 4. Verification and PR

- [x] 4.1 `uv run pyflakes src tests .github/scripts`, affected tests
  (`test_ndstg_panel.py`, NDSTG cases in `test_web_workbench.py`,
  `test_web_dev_reload.py`), `openspec validate ndstg-atlas-chapter-sources
  --type change`; record outputs verbatim. No full suite.
- [x] 4.2 Dev-mode (`FREEHAND_WEB_DEV=1`, `FREEHAND_UI_SCREENSHOTS`) screenshot
  self-check, both themes: first screenful is transport + graph; frame title
  shows `Ch.5–6 身份暴露/灭口`; rail headers show ranges without overflow;
  skipped note lists the three linkage mismatches. Not committed.
- [x] 4.3 Commit `83dec66` on `ChinaSand/ndstg-chapters`, pushed, PR #4 opened
  (not merged). PR body: summary, OpenSpec change, test evidence, diff stat
  proving `ndstg-data.js` untouched.
