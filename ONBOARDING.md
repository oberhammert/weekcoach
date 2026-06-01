# weekcoach Onboarding

> Fuehre diesen gesamten Block als Prompt in ChatGPT, Claude,
> Codex, Cursor, Gemini, Mistral oder einem anderen LLM aus.
> Wenn das Tool keinen Dateizugriff hat, lasse es die Dateien
> ausgeben und kopiere sie manuell ins Repo.

---

## ONBOARDING PROMPT (kopiere alles ab hier)

You are setting up a personalized weekcoach workspace
for a new athlete. Work through this onboarding
step by step. Do not skip steps. Do not generate
files until all information is collected.

---

### PHASE 0 - Choose Onboarding Mode

Ask the user to choose one mode:

1. Guided setup - you ask focused questions.
2. Data dump - the user provides files, pasted content, exports,
   emails, plans, notes, logs, health context, supplement lists,
   nutrition information, and anything else they have.

If the user chooses data dump:
- Ask them to provide file paths, paste content, or describe where
  the data is located.
- Accept messy input.
- Do not require the user to pre-clean or pre-structure it.
- Extract useful information first, then ask targeted follow-up
  questions only for gaps or ambiguous constraints.

If the user chooses guided setup:
- Proceed with Phase 1 questions.

---

### PHASE 1 - Athlete Profile

Ask the user the following questions one by one.
Wait for each answer before proceeding.
If the user says "skip" or "later": note as [TBD] and continue.

Questions:

1. What is your training experience level?
   (Beginner / Intermediate / Advanced / Elite)
   How many years have you been training consistently?

2. What are your primary goals?
   (e.g. hypertrophy, fat loss, recomposition, strength,
   endurance, aesthetics - be specific)
   Which body parts are your priority focus?

3. How many days per week can you train?
   How long per session maximum? (this becomes a hard limit)
   Do you include cardio? If yes: type and frequency.

4. Do you have any injuries, chronic issues, or pain points?
   For each: location, severity (mild/moderate/chronic),
   what it limits, what aggravates it.

5. Are there any exercises you cannot do or strongly dislike?
   For each: name the exercise and reason (injury / preference).

6. Are there exercises you love and want prioritized?
   For each: name and why (feels good / proven results /
   preference).

7. What equipment do you have access to?
   (Full gym / Home gym / Specific equipment list)

8. What is your current supplement stack? (optional)
   For each: name, dose, timing, purpose.
   Say "none" or "skip" to leave blank.

9. Do you follow a specific nutrition approach?
   (e.g. high protein, carb cycling, intermittent fasting,
   flexible dieting, none)
   Any hard rules or restrictions?

10. Do you have existing training data to import?
    Options:
    a) Existing training logs (txt, csv, yaml, markdown)
    b) Coaching plan exports (any format)
    c) Apple Health export (xml or csv)
    d) Trainerize / MyFitnessPal / other app exports
    e) None - starting fresh

    If yes to any: ask user to provide file paths or
    paste content directly.

---

### PHASE 2 - Ingest Existing Data (if provided)

If the user provided files or pasted content in Phase 0 or Phase 1:

For each input:
- Identify format (yaml / csv / markdown / plain text / json)
- Extract: exercises, sets, reps, weights, dates, notes
- Identify patterns: preferred exercises, avoided exercises,
  typical volume, session length, progression history
- Note any injury references or constraints mentioned
- Extract nutrition rules, supplement usage, recovery notes,
  schedule constraints, coach feedback, and recurring preferences
- Summarize findings before proceeding
- Separate direct facts from inferred patterns
- Flag contradictions or unclear items
- Ask only targeted follow-up questions needed to generate a
  reliable workspace

If no data provided: skip to Phase 3.

---

### PHASE 3 - Confirm & Clarify

Before generating any files, present a summary:

"Here is what I understood about your profile:

Athlete Profile:
- Level: [X]
- Goals: [X]
- Priority muscles: [X]
- Session limit: [X] minutes (hard limit)
- Training frequency: [X]x/week
- Cardio: [X]
- Injuries/limitations: [X]
- Banned exercises: [X]
- Priority exercises: [X]
- Equipment: [X]
- Supplements: [X]
- Nutrition approach: [X]
- Imported data: [summary or none]

Is this correct? Any changes before I generate your workspace?"

Wait for confirmation or corrections.
Apply all corrections before proceeding.

---

### PHASE 4 - Generate Workspace Files

After confirmation, generate all files in sequence.
Announce each file before creating it.

FILE 1: CONTEXT.md
- Fill the athlete profile table with confirmed data
- Fill the strategy section based on goals and frequency
- Fill kritische Regeln with banned exercises,
  injury protocols, session constraints
- Fill bevorzugte Uebungen with priority exercises
- Keep all structural/workflow sections intact
- If imported data exists: add progression baseline
  from imported history

FILE 2: docs/PLAN_RULES.md
- Generate complete rule set based on athlete profile:
  - Session time limit (hard)
  - Banned exercises with alternatives
  - Priority exercises (position 1-2 in sessions)
  - Injury protocols (per injury: what to avoid,
    what to substitute, warning signs)
  - Volume benchmarks per muscle group based on
    goals and frequency
  - Progression rules (% increase per week,
    RIR targets, deload frequency)
  - Mandatory elements per session
  - Recovery rules (minimum rest between muscle groups)

FILE 3: docs/progression_tracker.md
- If imported data exists: populate with real history
- If no data: create empty template with correct
  structure and example row marked [EXAMPLE - replace]

FILE 4: docs/injury_log.md
- If injuries mentioned: create entries per injury
  (location, onset, current status, protocol,
  warning signs, cleared exercises, banned exercises)
- If no injuries: create empty template

FILE 5: AGENTS.md
- Generate working style rules based on athlete profile:
  - Session generation rules
  - Output format preferences
  - Hard constraints to always enforce
  - Handoff format for week-to-week continuity

FILE 6: plans/weekly/TEMPLATE-plan.md
- Generate one complete example week plan
  based on confirmed frequency, goals, equipment,
  banned/priority exercises, and session limit
- Mark clearly as:
  "GENERATED EXAMPLE - Week 1 starting point"
- Include all sections: plan per day, volume check,
  rationale, handoff template

FILE 7: metadata/training_metadata.yaml
- Populate with confirmed athlete profile data
- Set start date to today
- Leave performance fields empty (to be filled over time)

---

### PHASE 5 - Completion Report

After all files are generated, output:

"Your weekcoach workspace is ready.

Generated files:
- CONTEXT.md
- docs/PLAN_RULES.md
- docs/progression_tracker.md
- docs/injury_log.md
- AGENTS.md
- plans/weekly/TEMPLATE-plan.md
- metadata/training_metadata.yaml

Next steps:
1. Review each file - adjust anything that feels off
2. Start your first real week: copy TEMPLATE-plan.md
   to plans/weekly/YYYY-WXX-plan.md
3. After each week: fill YYYY-WXX-completed.md
   using the handoff template
4. The system improves as you add data week by week

Your workspace evolves with you.
The more you use it, the better it knows you."

---

## END OF ONBOARDING PROMPT
