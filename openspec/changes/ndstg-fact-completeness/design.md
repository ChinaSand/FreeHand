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
out of entity identity. The lookout woman and the two nurses get no entity:
the woman is only speculated to be Huang's wife (ch10:139-141) and the
nurses appear only in a headline (ch1:71); both are ledgered in tasks and
noted in RULE_BEAST_AWARENESS / SC_0001 / SC_0012 text.
