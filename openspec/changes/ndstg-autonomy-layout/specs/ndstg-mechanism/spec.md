# ndstg-mechanism (delta)

## MODIFIED Requirements

### Requirement: Workflow rides skill, slash commands, and user hooks only

NDSTG capability SHALL reach the model only through bash
(`freehand ndstg`), the `ndstg` skill, the slash commands, and
optional user hooks (`pre_bash` blocking aside, hooks write logs
only); no model tool, sub-agent, prompt change, or `runtime/` change
SHALL be introduced. The skill SHALL document the flow, the schema
constraints, and the validate→eval→audit loop; every fact stays
traceable to a chapter line.

#### Scenario: Skill is discoverable

- **WHEN** a session starts in this repository
- **THEN** the `ndstg` skill (name and description with 解构/图谱/NDSTG/时空
  triggers) is listed from `.freehand/skills/ndstg/SKILL.md`

#### Scenario: No model-visible surface changed

- **WHEN** the change is applied
- **THEN** `prompt.md`, `tool_specs` and `src/freehand/runtime/` are
  untouched

## ADDED Requirements

### Requirement: Workflow docs carry no case material

The skill, the three commands and the AGENTS.md NDSTG section SHALL
state only generic rules and decision procedures: no book title,
personal names, chapter/scene/tick numbers, concrete events, or case
numbers. Degenerate claims SHALL be rewritten as rule + judging
procedure, never as anecdote. The spec deltas of this change SHALL
likewise carry no case material, so syncing specs persists none.

#### Scenario: Workflow docs carry no case material

- **WHEN** the skill, the three commands, the AGENTS.md NDSTG section
  and this change's spec deltas are scanned against the test wordlist
  (book title, cast names/aliases, numbered chapter/scene/tick
  patterns, concrete case words)
- **THEN** no wordlist entry matches

### Requirement: Arguments resolve through fallback chains

The docs SHALL resolve missing arguments through written fallback
chains (data path; chapter directory with the novel-originals root
named generically and probed in a written order), asking one
consolidated options-bearing question only when candidates are
indistinguishable or deletion is irreversible. Participant-state and
drift WARNs follow the written procedures (`spatially_unified: false`
exemption included).

#### Scenario: Missing arguments resolve without asking

- **WHEN** a slash command runs with no data-path argument
- **THEN** the agent resolves the path through the fallback chain and
  proceeds; it asks one consolidated question only if candidates are
  indistinguishable or deletion is irreversible

### Requirement: Candidates disposed, completion judged autonomously

The docs SHALL dispose audit candidates per item (grounded → modelled,
noise → named in the report), run eval per tick (consistency = each
participant's slice location equals its state `location_id`), and
complete only when validate is clean, eval is consistent and every
candidate is disposed. Three fruitless rounds on one class SHALL
escalate in the report, not stop the run; the final message states the
verdict and never ends in a question.

#### Scenario: Candidate disposition is complete

- **WHEN** a fix run ends
- **THEN** every audit candidate is modelled with a line anchor or
  named as noise, and the report states the verdict without ending in
  a question
