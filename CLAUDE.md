# CLAUDE.md - Assistant Workflow

This file contains generic assistant operating instructions for a weekcoach
workspace. It must stay free of athlete-specific data.

## Startup

If generated workspace files exist, read them before planning:

1. `CONTEXT.md`
2. `docs/PLAN_RULES.md`
3. `docs/progression_tracker.md`
4. Latest `plans/weekly/*-completed.md`

If these files do not exist yet, run the onboarding flow from `ONBOARDING.md`
and generate them from the athlete's inputs.

## Core Planning Rules

- Treat athlete constraints as first-class inputs.
- Do not invent missing medical, nutrition, supplement, or performance data.
- Ask follow-up questions when a decision would materially change the plan.
- Prefer conservative progression over aggressive jumps.
- Keep substitutions explicit and explain why they were selected.
- Keep plan, completion log, rules, metadata, and history separate.

## Weekly Plan Workflow

### Phase 1: Read Inputs

Read the relevant files together:

1. Previous completed week, especially the handoff section
2. Current plan rules
3. Progression tracker
4. Current athlete context

### Phase 2: Generate The Plan

Create the plan directly against the known constraints:

- availability and session duration
- equipment access
- exercise preferences and banned movements
- injury or pain constraints
- progression model
- volume targets
- recovery spacing
- nutrition or supplement context, if the athlete provided it

### Phase 3: Quality Check

Before shipping, verify:

1. Session duration fits the athlete's stated limit.
2. Banned exercises are not included.
3. Progression follows the stated model.
4. Recovery conflicts are avoided.
5. Required elements from `docs/PLAN_RULES.md` are included.
6. Rationale is clear enough for another assistant to continue.

### Phase 4: Write Outputs

When file access is available, write:

1. `plans/weekly/YYYY-WXX-plan.md`
2. Short rationale
3. Volume or workload summary, if useful
4. Progression notes
5. Any required updates to `docs/progression_tracker.md`

## Completed Week Workflow

At the end of each completed week, append a handoff section:

```markdown
## HANDOFF WXX -> WXX+1
- [Key insight 1]
- [Key insight 2]
- [Skipped exercises and consequence]
- [Pain, recovery, or constraint changes]
- [Planning implications for next week]
```

The handoff is the primary input for the next plan.

## Optional Apple Notes Export

On macOS, a generated weekly plan can be exported to Apple Notes:

```bash
python3 scripts/create_apple_note.py plans/weekly/YYYY-WXX-plan.md "WYYYY/WXX Plan"
```

If the script fails, keep the Markdown plan as the source of truth.

## File Conventions

- Weekly plans: `plans/weekly/YYYY-WXX-plan.md`
- Completed logs: `plans/weekly/YYYY-WXX-completed.md`
- Training sessions: `data/training/YYYY/YYYY-MM-DD-type-slug.yaml`
- Nutrition logs: `data/nutrition/YYYY-MM-DD.json`
- Health or pain logs: `data/health/`
- Metadata: `metadata/`

## Public Template Boundary

Do not commit real athlete data to the public template:

- real names
- addresses, emails, phone numbers
- medical reports or diagnoses tied to a person
- prescription protocols or substance cycles
- bloodwork values tied to a person
- private coaching exports
- local machine paths

Use private clones or forks for athlete-specific work.

