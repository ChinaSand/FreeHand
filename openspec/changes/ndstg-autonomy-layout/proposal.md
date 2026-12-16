# NDSTG autonomy: tighter focus frame + generic autonomous workflow docs

## Why

Two independent defects ship together:

1. **Panel crowding (layout).** The focus frame currently admits every entity
   anchored at the primary location OR listed as a scene participant, so at
   the funeral-tearoom tick the frame already holds seven members including
   two participants physically in the hall; at the hotel tick it holds
   fifteen, more than the frame fits. Non-participant carried family members
   render their full name pills on the primary ring, the frame title sits
   under the nodes in paint order and is obscured, and the innermost ring
   passes through the anchor card itself. DOM measurement (world boxes,
   §design) finds focus-box collisions at every crowded tick sampled and
   28–45 overlapping pairs across the whole graph at the last ticks.
2. **Case-bound workflow docs.** The skill, the three slash commands and the
   AGENTS.md NDSTG section are written around one book's incidents, name the
   current cast in pitfalls, and block on "ask the person" at three points
   (missing arguments, participant warnings, three failed rounds). A fresh
   project cannot reuse them, and the agent stops instead of closing the
   loop.

## What Changes

### A. Focus membership, rings and quiet context (atlas panel)

- Focus membership tightens to one predicate, shared by the cluster layout
  and the frame box: an entity is a focus member only when it participates
  in the current scene **and** its current state anchors at the scene's
  primary location (a state without a usable `location_id` anchors at the
  primary by definition). The primary anchor itself is always a member.
  Everything else — non-participants at the primary, participants anchored
  elsewhere — renders as outer-ring context at its own anchor; the frame
  encloses focus members only. Belonging edges already follow each node's
  own anchor, so cross-place participants stay connected without entering
  the frame.
- Ring geometry becomes a function of focus count `n` and the anchor's free
  space `f` (distance to the nearest world edge, centre itself clamped
  inside the margin): inner ring radius `r1 = min(158, max(132, f - 96))`,
  second ring `r2 = r1 + 96`; ring band 1 covers ordered members 1–6, band 2
  the rest. Angles keep the shipped ladder (1: −55°, 2: −35°/−145°,
  3: −25°/−90°/−155°, else even −90° + k·360°/m). Pill centres clamp inside
  the world with per-kind half-widths, so no member is clipped by the left
  or right edge.
- Carried non-participants (state tick ≠ cursor, absent from the current
  scene) get a quiet rendering: dashed card, dimmed, and at fit/low zoom
  the name text is hidden — shape only — until hover, selection or keyboard
  focus. Carried participants keep readable names.
- The frame group paints last (after nodes and edge pills) and the title
  gains a solid backing strip, so no node can cover the title text; the
  dashed rect and progress bar stay non-interactive.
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
