# Show all source chapters and shipped scene fields in the NDSTG atlas panel

## Why

The demo data is many-to-many (10 chapters / 12 scenes / 20 ticks): a scene can
belong to two chapters (`scene.source_chapters`, e.g. SC_0012 ∈ CH_0009+CH_0010).
The panel only ever resolved the *first* chapter containing a scene — the rail
header and the focus-frame title both used `chapters.find(...)` — so CH_0010
《第三张纸条》 never appeared anywhere and the 12 rail columns read as one
chapter per scene. Four more shipped fields were invisible: `chapter.title`,
`scene.factual_summary` (the state block showed only `tick.summary`),
`scene.spatially_unified` / `scene.temporally_continuous` (top-level booleans),
and `chapter.tick_range`.

## What Changes

- **All source chapters shown**: a new pure helper `ndstgSceneChapters(project,
  scene)` returns the scene's chapters ordered by chapter number, with
  `scene.source_chapters` (numbers) silently authoritative; `chapter.scene_ids`
  is the fallback only when no valid source numbers remain (unknown numbers
  yield no chapters and are reported in the skipped list). `chapter.scene_ids`
  is a tick-containment partition that legitimately diverges from provenance,
  so no union is shown. The rail header, focus-frame
  title and state-block meta all use it, sharing one label helper
  `ndstgChapterLabel(list, withTitles)`: single chapter `Ch.5 身份暴露` /
  `第5章 身份暴露`; contiguous multi-chapter `Ch.5–6 身份暴露/灭口` /
  `第5–6章 身份暴露/灭口`; non-contiguous numbers list individually.
  `ndstgFocusBox` gains a `chapters` array; its `chapter` field keeps the
  first source chapter for existing callers/tests.
- **Chapter titles visible**: titles ride in the focus-frame title and the
  state-block meta. In English mode the book's Chinese titles are shown as-is
  (`Ch.5 身份暴露`) — no translations are invented; the design records this.
- **Chapter tick ranges visible, never confused with the scene range**: the
  state-block meta lists each source chapter's own `tick_range` beside its
  label (`Ch.5 T9-11 · Ch.6 T12-13`); the rail's range row keeps showing the
  scene's `tick_range` and carries the full chapter label (+ titles) in its
  `title` attribute. Multi-chapter scenes list per-chapter ranges (design
  decision, no "overlap" merge label).
- **`factual_summary` is the state block's main text** (one paragraph per
  scene, ~100 chars); the per-tick line drops to a secondary row prefixed
  `Tick N · …`. With no scene at the cursor only the tick line shows.
- **Spacetime-unity markers**: `ndstgSpacetimeLabel(scene)` maps the top-level
  booleans to short meta-line segments — true → `One place` / `Continuous
  time` （同一地点/时间连续）, false → `Across places` / `Time break`
  （跨地点/时间断层）, missing → segment omitted (back-compatible).
- **Bad linkage values reported, divergence silent**: provenance/partition
  divergence (SC_0003, SC_0006, SC_0010) shows no note. Instead, a mount-time
  pass reports genuinely invalid values once in the skipped list: raw
  `source_chapters` entries that are non-integer, ≤0, or have no chapter
  object; scenes resolving to no chapters; orphan chapters; invalid chapter
  `tick_range`; missing `factual_summary`; non-boolean unity fields.
  Data itself is untouched.
- **Rail overflow guard**: the 132px rail header now clips with ellipsis
  (full text already in the range row's `title`); mount order (transport +
  graph first) is unchanged.

Out of scope: `ndstg-data.js` contents (zero diff — no tick/scene/entity/edge
added, removed or renumbered; `tick_range`/`scene_ids`/`source_chapters`
values unchanged), server endpoints and helper semantics (`ndstgStateAt`,
`ndstgVisible`, `ndstgClusterLayout` unchanged; `ndstgFocusBox` only gains the
`chapters` array), the dual theme variable system, model-visible text, and
archiving this change.

## Capabilities

### Modified Capabilities
- `ndstg-atlas-panel`: chapter attribution becomes many-to-many (rail header,
  focus-frame title, state-block meta + chapter ranges), `factual_summary`
  becomes the state block's main text with the tick summary demoted, and
  spacetime-unity markers appear in the meta line.

## Impact

- `src/freehand/web/workbench.js`: three new pure helpers
  (`ndstgSceneChapters`, `ndstgChapterLabel`, `ndstgSpacetimeLabel`) exported
  for tests; rail header + frame title + state block switched to them;
  mount-time bad-value validation in the skipped list; mount order unchanged.
- `src/freehand/web/panels.css`: `.ndstg-rail-top` ellipsis; `.ndstg-state-tick`
  row style.
- `tests/test_ndstg_panel.py`: Node direct-call tests for the new helpers and
  `ndstgFocusBox.chapters`. `tests/test_web_workbench.py`: multi-chapter rail/
  frame/meta assertions, CH_0010 visibility hard assertion, factual-summary
  stability across ticks, unity antonyms, narrow-column clipping.
  `tests/test_web_dev_reload.py` unchanged (regression run).
- No change to `src/freehand/runtime/`, model-visible text, or `CHANGELOG.md`.
