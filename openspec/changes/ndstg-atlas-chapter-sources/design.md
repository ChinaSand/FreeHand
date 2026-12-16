# Design: ndstg-atlas-chapter-sources

Context: the panel (from `ndstg-atlas-panel`, reshaped by `ndstg-atlas-ui-polish`)
resolved a scene's chapter with `chapters.find(c => c.scene_ids.includes(scene))`
in two places, so multi-chapter scenes lost every chapter but the first. Shipped
data facts (verified against `ndstg-data.js` at HEAD 59e98b1): 10 chapters /
12 scenes; `scene.source_chapters` is a number array like `[9, 10]`; the two
linkages agree except SC_0003 (`source_chapters [3,4]` vs only CH_0003 listing
it), SC_0006 (`[5,6]` vs only CH_0005) and SC_0010 (`[8,9]` vs only CH_0008);
`spatially_unified`/`temporally_continuous` are top-level booleans on the scene
(no nested `spatiotemporal_rule`). This change is display-only: `ndstg-data.js`
has a zero diff.

## Source of truth: `source_chapters`, `scene_ids` fallback

`ndstgSceneChapters(project, scene)` maps `scene.source_chapters` numbers to
chapter objects, de-duplicated and sorted ascending; numbers with no matching
chapter object are dropped. Only when `source_chapters` is absent/empty does
it fall back to chapters whose `scene_ids` include the scene (sorted by number).
`source_chapters` wins because it is the scene-side declaration of the arc the
scene was extracted from; `scene_ids` mismatches are data quirks to surface,
not to silently override. The panel cross-checks both directions once at mount
and appends mismatches (`SC_0003（来源章节以 source_chapters 为准：CH_0003、CH_0004）`)
to the existing skipped list — the same note row that already reports invalid
ranges and missing endpoints.

## Labels (`ndstgChapterLabel`)

One helper formats the chapter list for rail, frame and meta so the three
surfaces cannot drift:

- single: `Ch.5 身份暴露` / `第5章 身份暴露`
- contiguous multi: numbers collapse to a range, titles join with `/`:
  `Ch.5–6 身份暴露/灭口` / `第5–6章 身份暴露/灭口`
- non-contiguous: listed individually (`Ch.2, Ch.4` / `第2章、第4章`) — a range
  would falsely claim the chapters in between
- `withTitles=false`: numbers only (`Ch.9–10`), used where width is scarce
  (rail header) and per-chapter range prefixes in the meta line

Titles are the records' Chinese book titles in both languages. English mode
shows `Ch.5 身份暴露`; no English translations exist in the data and none are
invented — the number carries the locating function, the Chinese title is
provenance text (same treatment as scene titles, which are already Chinese in
en mode).

## Chapter tick ranges: per-chapter listing

Meta lists each source chapter's own range next to its label
(`Ch.5 T9-11 · Ch.6 T12-13`); the scene's range exists only in the rail's
range row and the readout. Per-chapter listing was chosen over a merged union
labelled "章范围重叠": the ranges genuinely differ (CH_0009 `T18-20` vs
CH_0010 `T19-20` for SC_0012 `T19-20`), and a union would look exactly like a
scene range. Labelling each range with its chapter keeps the two scales
unmistakable without inventing a merging rule.

## `factual_summary` hierarchy

The state block becomes: title, meta line, `factual_summary` paragraph
(scene-level, stable while the cursor moves inside the scene), tick line
(`Tick N · tick.summary`, one row, changes per tick), participant chips. As
the cursor crosses into another scene the paragraph swaps with the scene.
With no scene at the cursor (impossible in shipped data, possible in
principle) the summary paragraph is empty and only the tick line shows —
same fallback as before, one row lower.

## Unity markers: three states, never silent

`ndstgSpacetimeLabel` maps each top-level boolean independently:

| field | true | false | missing/other |
|---|---|---|---|
| `spatially_unified` | One place / 同一地点 | Across places / 跨地点 | omitted |
| `temporally_continuous` | Continuous time / 时间连续 | Time break / 时间断层 | omitted |

`false` must render: omitting it would make a fragmented scene read as
unified. Non-boolean values (absent in shipped data) fall in the missing
bucket rather than being guessed at.

## `ndstgFocusBox` compatibility

`ndstgFocusBox` returns `chapters: ndstgSceneChapters(...)` and keeps
`chapter: chapters[0] ?? null`. The frame-title caller reads `chapters`
(falling back to `[chapter]` for any older box shape); the existing test
asserting `chapter === CH_0009` at tick 20 still passes, and a new assertion
pins `chapters === [CH_0009, CH_0010]`.

## Rail width

The narrowest surface is the 132px rail column. The header shows number-only
labels (`SC_0012 · Ch.9–10` ≈ 18 mono chars ≈ 120px at 11px) with ellipsis
clipping as backstop; the range row's `title` attribute carries the full
label with titles, and the state-block meta repeats it in full. Mount order
(transport + graph in the first screenful) is untouched — this change adds
text inside existing rows, not new rows above the graph.

## Known limitations

- Frame title can still run long for a hypothetical 3+-chapter scene; SVG
  text has no ellipsis, and the frame is wide enough in shipped data
  (two chapters max). Revisit only if the data grows a third source chapter.
- English users see Chinese chapter titles (see Labels) — accepted; machine
  translation of book titles would invent names.
