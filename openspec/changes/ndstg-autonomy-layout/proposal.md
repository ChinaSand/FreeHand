# NDSTG autonomy: tighter focus frame + generic autonomous workflow docs

## Why

Two independent defects ship together:

1. **Panel crowding (layout).** The focus frame admitted every entity
   anchored at the primary location OR listed as a scene participant, so
   crowded ticks held more members than the frame fits, including
   participants physically at other places. Non-participant carried
   members rendered full name pills on the primary ring, the frame
   title sat under the nodes in paint order and was obscured, the
   innermost ring passed through the anchor card itself, and long
   titles could be shifted off the world edge. DOM measurement (world
   boxes, §design) found focus-box collisions at every crowded tick
   sampled and dozens of overlapping pairs across the whole graph at
   the last ticks.
2. **Case-bound workflow docs.** The skill, the three slash commands and the
   AGENTS.md NDSTG section are written around one book's incidents, name the
   current cast in pitfalls, and block on "ask the person" at three points
   (missing arguments, participant warnings, three failed rounds). A fresh
   project cannot reuse them, and the agent stops instead of closing the
   loop.

## What Changes

### A. Focus membership, rings and quiet context (atlas panel)

- Focus membership tightens to one predicate, implemented in both the
  cluster layout and the frame box: an entity is a focus member only
  when it participates in the current scene **and** its current state
  anchors at the scene's primary location (a state without a usable
  `location_id` anchors at the primary by definition). The primary
  anchor is a member once it has appeared. Everything else —
  non-participants at the primary, participants anchored elsewhere —
  renders as context preferably at its own anchor; the frame encloses
  focus members only. Belonging edges already follow each node's own
  anchor, so cross-place participants stay connected without entering
  the frame.
- Ring geometry becomes a function of the anchor's free space `f`
  (centre distance to the nearest world edge): preferred radii
  `r1 = min(158, max(132, f - 96))`, `r2 = r1 + 96`; band 1 covers
  ordered members 1–6, band 2 the rest. Angles keep the shipped ladder
  (1: −55°, 2: −35°/−145°, 3: −25°/−90°/−155°, else −90° + k·360°/m);
  the search rotates at a radius before growing it. Pill centres clamp
  inside the world with per-kind half-widths (characters via the shared
  name-length formula). Radii are preferred, not guarantees: when no
  clean spot exists the placement degrades with a flagged kind and a
  one-line panel notice.
- Carried non-participants get a quiet rendering under the exact
  conjunction in the delta spec (non-location, non-faded, state tick ≠
  cursor, non-participant, and k < 0.75 or within 0.02 of the fit
  scale): dashed, dimmed, name/status hidden — shape only — until
  hover, selection or keyboard focus, with a hidden-label hint in the
  zoom row. Carried participants keep their pill names (the `.zoom-low`
  status hiding still applies to everyone below 0.75).
- The frame group paints last (after nodes and edge pills), the whole
  group is non-interactive, and the title gains a solid backing strip
  sized to the shown text, so no node can cover the title text. Long
  titles truncate with an ellipsis keeping the scene id; the full text
  rides on `<title>`/aria-label.
- Non-primary, non-participant-hosting anchors dim (card stroke/fill and
  name) via an `anchor-dim` class that clears on hover/focus/selection.
- `canvas_pos` micro-adjustments only where a crowded pair needs it
  (geography preserved); validate stays 24 PASS / 0 WARN / 0 FAIL.

Out of scope for A: transport/rail/detail/pan-zoom/keyboard semantics,
edge classes and pills, data facts (no entity/state/edge edits),
`runtime/`, prompt/tool text.

### B. Generic autonomous workflow (skill / commands / AGENTS.md)

- `.freehand/skills/ndstg/SKILL.md`, `.freehand/commands/ndstg-*.md` and the
  AGENTS.md NDSTG section are rewritten as rules + decision procedures with
  **zero case material** (no book title, personal names, chapter/tick/scene
  numbers, concrete events or case numbers). The mapping from each deleted
  case to its generic rule lives only in `design.md` and the test wordlist.
- Autonomy closure replaces every ask-first/stop-and-report step: a written
  fallback chain for data path and chapter directory (argument → session
  path → shipped demo path → `ndstg_project/` probe; argument → AGENTS.md
  convention probe → `project.source_chapters` file search), with a single
  consolidated question only when candidates are indistinguishable or the
  action is irreversible. Audit candidates are disposed by the agent one by
  one (grounded → modelled, noise → named in the report). Completion =
  validate clean + eval consistent + every candidate disposed; an item that
  cannot be grounded is reported with its evidence gap while the rest
  continues. Three fruitless rounds on one class of problem escalate in the
  report, never a full stop.
- AGENTS.md NDSTG section shrinks to ≤35 lines of generic discipline.

Out of scope for B: changing `freehand ndstg` CLI behaviour, the user-level
skill copy (`~/.freehand/skills/`, coordinator syncs after merge), demo data
facts.

## Capabilities

### Modified Capabilities

- `ndstg-atlas-panel`: focus-membership predicate, ring radii formula,
  pill world clamping, carried-quiet labels, frame paint order + title
  strip, anchor dimming. Transport/rail/detail/pan-zoom/keyboard unchanged.
- `ndstg-mechanism`: workflow requirement rewritten — generic rules +
  autonomous closure (fallback chain, candidate disposition, completion
  bar) replace case pitfalls and ask/stop steps; CLI behaviour unchanged.

## Impact

- `src/freehand/web/workbench.js` (cluster layout, focus box, draw paint
  order, carried-quiet class), `src/freehand/web/panels.css` (quiet/dim/
  title-strip styles), `src/freehand/web/ndstg-data.js` (`canvas_pos`
  micro-adjustments only, validate 24 PASS).
- `.freehand/skills/ndstg/SKILL.md`, `.freehand/commands/ndstg-deconstruct.md`,
  `ndstg-fix.md`, `ndstg-verify.md`, `AGENTS.md`.
- Tests: `tests/test_ndstg_panel.py` (focus/ring/no-overlap node-helper
  assertions), `tests/test_web_workbench.py` (browser DOM assertions:
  focus pills disjoint, title on top, quiet labels in fit view),
  `tests/test_ndstg_tool.py` (doc-genericity wordlist + autonomy phrases).
