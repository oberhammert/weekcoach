# weekcoach

**weekcoach** is a local-first coaching workspace template for building personalized weekly training systems with any capable LLM assistant: ChatGPT, Claude, Codex, Cursor, Gemini, Mistral, or a local model.

It works best when the assistant can read and write files in the repository. It also works in chat-only tools if you paste the generated file contents into the repo manually.

The repository starts intentionally empty. During onboarding, the athlete either answers a few focused questions or drops in everything they already have: emails, old plans, exports, notes, screenshots transcribed to text, nutrition logs, injury notes, and training history. The assistant extracts the signal, asks only for missing context, and generates the actual workspace files for that athlete.

## What It Does

weekcoach helps turn scattered coaching information into a structured, reusable training workspace:

- Build personalized weekly training plans from athlete goals and constraints
- Keep session limits, equipment access, injuries, and exercise preferences visible
- Track progression rules, volume targets, substitutions, and deload logic
- Organize training, nutrition, health, supplement, and review data in predictable folders
- Create week-to-week continuity through completed logs and handoff notes
- Let any capable LLM assistant work from the same file structure, whether repo-aware or chat-only

## What It Is Based On

The template is designed around common public coaching and strength-training best practices:

- Progressive overload with conservative load jumps
- Volume management by muscle group and goal priority
- RIR/RPE-based effort control
- Deloads and recovery-aware planning
- Exercise substitution logic for equipment, pain, and preference constraints
- Session time caps for adherence
- Structured review loops after each week
- Clear separation between plan, completion log, metadata, and long-term progression tracking

It is not tied to one coach, one athlete, one split, or one methodology. The onboarding turns the generic framework into an individual workspace.

## Health, Injuries, Nutrition, And Supplements

weekcoach can store health constraints, injury limitations, nutrition rules, and supplement information because those factors often affect training decisions.

Important boundaries:

- This is not medical advice.
- Diagnosis, prescription medication, bloodwork interpretation, and treatment decisions belong with qualified professionals.
- Supplements are optional profile data, not recommendations.
- The system should document what an athlete already uses or wants considered, then help keep planning consistent with that context.
- Any pain or injury workflow should be treated as a planning constraint and reviewed conservatively.

## Quick Start

1. Clone the repository.
2. Open [SETUP.md](./SETUP.md).
3. Run the onboarding prompt from [ONBOARDING.md](./ONBOARDING.md) in ChatGPT, Claude, Codex, Cursor, Gemini, Mistral, or another capable LLM.
4. Choose one onboarding mode:
   - **Guided setup:** answer a small set of questions about goals, schedule, equipment, constraints, nutrition, supplements, and history.
   - **Data dump:** provide everything you have, including emails, plans, exports, logs, notes, and context. The assistant will infer the structure and ask follow-up questions only where needed.
5. Review the generated workspace before using it for real training.

If you prefer manual setup, fill out [docs/templates/athlete_profile_template.md](./docs/templates/athlete_profile_template.md) and ask your assistant to generate the workspace from it.

## Onboarding Modes

### Guided Setup

Best if you are starting from scratch or want a clean setup. The assistant asks for:

- Training level and goals
- Weekly availability and session time limit
- Cardio preferences
- Injuries, pain points, and hard constraints
- Exercise preferences and banned movements
- Equipment access
- Nutrition approach and supplements
- Existing data, if any

### Data Dump

Best if you already have history. Put files into the repo or paste content directly:

- Old weekly plans
- Completed logs
- Coach emails or check-ins
- Trainerize, MyFitnessPal, Apple Health, Garmin, Strong, Hevy, spreadsheet, YAML, CSV, Markdown, or text exports
- Nutrition notes
- Supplement lists
- Injury notes
- Bodyweight or measurement history
- Anything else that explains how you train

The assistant should not blindly copy the dump into the workspace. It should extract useful patterns, identify constraints, summarize what it found, ask for missing decisions, and then generate clean structured files.

## Repository Structure

```text
weekcoach/
├── SETUP.md                         # Human-readable setup guide
├── ONBOARDING.md                    # Full interactive onboarding prompt
├── README.md                        # Project overview
├── CLAUDE.md                        # Assistant workflow logic
├── CHANGELOG.md                     # Project history
├── LICENSE
│
├── data/
│   ├── training/                    # Generated or imported training logs
│   ├── nutrition/                   # Nutrition logs or targets
│   ├── health/                      # Health constraints, pain logs, measurements
│   └── coaching/                    # Optional imported coaching material
│
├── docs/
│   ├── templates/                   # Fillable templates and schemas
│   ├── archive/                     # Optional generated/archive material
│   └── project_overview.md          # Technical structure and schema notes
│
├── plans/
│   ├── weekly/                      # Weekly plans and completed logs
│   ├── monthly/                     # Monthly reviews or plans
│   ├── phases/                      # Phase definitions
│   ├── rehab/                       # Rehab or constraint-specific templates
│   ├── nutrition/                   # Nutrition planning templates
│   └── snapshots/                   # Plan-start snapshots
│
├── metadata/                        # Generated athlete/workspace metadata
├── legacy/                          # Optional imports kept for reference
└── scripts/                         # Utility scripts
```

Most folders contain only `.gitkeep` in the public template. They are populated by onboarding or by future usage.

## Generated Workspace Files

The onboarding flow is expected to generate or update:

- `CONTEXT.md` - current athlete profile and operating context
- `docs/PLAN_RULES.md` - hard rules, substitutions, progression model, and quality checks
- `docs/progression_tracker.md` - key lifts and progression history
- `docs/injury_log.md` - injury constraints or an empty template
- `AGENTS.md` - assistant-specific operating instructions
- `plans/weekly/TEMPLATE-plan.md` - first generated example week
- `metadata/training_metadata.yaml` - structured workspace metadata

These files are not included in the clean public template because they should be athlete-specific.

## Typical Workflow

1. Run onboarding and generate the initial workspace.
2. Review the generated rules and adjust anything that feels wrong.
3. Copy `plans/weekly/TEMPLATE-plan.md` to a real week file such as `plans/weekly/YYYY-WXX-plan.md`.
4. Train the week.
5. Create a completed log with what actually happened.
6. Add a handoff section with lessons, skipped exercises, pain notes, and next-week constraints.
7. Generate the next week from the previous completed log, current rules, and progression tracker.

## Optional Apple Notes Export

On macOS, weekcoach can create an Apple Notes version of a weekly plan with the included helper script:

```bash
python3 scripts/create_apple_note.py plans/weekly/YYYY-WXX-plan.md "WYYYY/WXX Plan"
```

This uses local AppleScript through `osascript`, so it only works on macOS with Apple Notes available. It is optional: the core workflow remains plain Markdown/YAML/JSON files in the repository.

## Design Principles

- **Local-first:** your data lives in your repo.
- **Transparent:** every decision should be inspectable in Markdown/YAML/JSON.
- **Personalized:** constraints and preferences are first-class inputs.
- **Conservative:** progression should respect recovery, pain, and adherence.
- **Composable:** plans, logs, metadata, and templates stay separate.
- **Assistant-friendly:** files are structured so AI tools can reason over them without hidden state.

## Privacy Model

The public repository is a template. Do not commit private athlete data unless the repository is private.

Recommended practice:

- Keep the public template clean.
- Use a private fork or private clone for personal data.
- Do not commit real names, addresses, emails, medical reports, prescription protocols, bloodwork, or sensitive health data.
- Treat imported coaching exports as private unless explicitly cleaned.

## Current Template State

This repository intentionally contains no real athlete history, coaching exports, training logs, health logs, or nutrition logs. The folder structure is preserved so onboarding can populate it consistently.
