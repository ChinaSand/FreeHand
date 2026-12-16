# Design

Reuse-tick completion: every new fact anchors to a tick that already carries
that moment, so `changed_entities`/`changed_edges` extend in place and no
scene/chapter ranges move. Participants gain state points at the tick that
already shows them acting; locations that share a scene get
`spatially_unified: false` instead of invented drift.

Anchoring rules: each new state summary carries chapter:line; two-source
facts (e.g. pistol shooter: shot in ch1, named in ch4) cite both and never
merge the later reveal into the earlier tick. Hedged items (family beasts,
wife identity, persona dominance) are labelled 推测 in summaries and kept
out of entity identity. The two nurses get no entity (headline only,
ch1:71, ledgered and noted in SC_0001). After review, the lookout woman and
Li parents ARE modelled as hedged entities (ENT_LOOKOUT_WOMAN T20 only with
identity kept 推测; ENT_LI_PARENTS T10/T11 unnamed) so the 100% bar holds for
facts that act in the text; only pure headline/unnamed-victim noise stays
unmodelled.

Review-fix semantics (PR #6):
- Item nodes: 4-point diamond polygon, points set at draw time from
  viz_base.size, fill from state viz_state.color (fallback type color), so
  items stay visible at zoom-low when labels hide. Item colors are disjoint
  from rule/character/location/type-default palettes.
- Location anchors: canvas_pos is a presentation hint; overlap check is WARN
  (CANVAS_MIN_DX 0.21 / CANVAS_MIN_DY 0.11 = >176/832 and >56/512 world
  units for the 176x56 anchor cards), because structural validity does not
  depend on layout. Reference-before-debut is FAIL (NDSTG_LOCATION_ANCHOR):
  a state pointing at a place whose first state is later would anchor to a
  node not yet on stage, which is a referential error like STATE_LOCATION.
- Edge endpoints: an edge state at tick T needs both endpoints inside their
  lifespans (carry-forward counts); outside is FAIL. Retrospective facts
  (identity reveal about the dead, atemporal topology) carry
  `retrospective: true` on that state; renderer draws them faded / never
  "hot" and detail labels "retrospective reveal @Tick T".
- Carried states: renderer styles a node whose current state tick < cursor
  with `.carried` (reduced opacity + dashed outline); detail shows
  "State @Tick N (carried forward to Tick M)"; eval reports status
  `carried` (was `active`) so stale carried points are not read as fresh.
  Lifespans are still min..max state ticks (validator invariant); family
  long gaps are explicit reappearance states (T1/T2/T16) rather than
  in-place mutations.
- Crowded clusters: focus groups > 6 members split inner (6) + outer ring.
- Audit substring suppression: only 2-char fragments of known names are
  suppressed as fragments; >=3-char candidates are never dropped by
  containment (only known-prefix fragments are logged in
  `person_candidates_suppressed` with reason) — a real 3-char person cannot
  vanish behind a known name.
- Parallel QINGLING->GAOYANG interaction edges are intentional: each
  records a distinct recurring relation at a different tick/scene (test,
  accusation, reveal, collaboration); they are not duplicates to merge.
