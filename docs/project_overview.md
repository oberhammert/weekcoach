# Training Knowledge Base – Struktur & Standards

## Hauptverzeichnisse
```
trainings/
├── data/
│   ├── training/2025/            # YAML-Sessions, maschinenlesbar
│   ├── training/2026/            # YAML-Sessions 2026
│   ├── training/index.json       # Übersicht aller Trainingseinträge
│   ├── coaching/                 # Historische ATP Performance Coaching-Daten
│   │   ├── plans/                # 37 Trainingspläne als Markdown (2018-2025)
│   │   ├── communication/        # Trainer-Klient-Kommunikation
│   │   └── reference/            # Exercise Inventory, Master History, Stats
│   ├── nutrition/2025/           # Tagesbezogene Ernährungs-JSONs
├── analytics/                    # Auswertungen & Review-Skripte
├── docs/                         # Richtlinien & Templates
├── legacy/                       # Rohdaten (TXT, historische Notizen)
├── plans/                        # Aktuelle/kommende Trainingspläne
├── reviews/                      # Wöchentliche / monatliche / quartalsweise Reviews
├── scripts/                      # Hilfsskripte (Migration, Checks)
└── metadata/                     # Projekt-Metadaten & Konfiguration
```

## Trainings-Schema (YAML)
```yaml
date: '2025-09-22'        # ISO-Format (Pflicht)
day: Monday               # Vollständiger Wochentag
type_label: Glutes + Lower Power
type: glutes-lower-power   # slug (siehe Tabelle unten)
plan_label: phase Week 1 (80% Volume)
plan: phase-week-1-80-volume # slug
duration_target_min: 65    # numerischer Zielwert (Minuten)
duration_target_label: 65 min
status: logged
source_file: legacy/raw_training_logs/... # Link auf ursprüngliche Quelle
tags:
  - current-plan           # generische Tags für Filter
  - glutes-lower-power
exercises:
  - name: Hip Thrust (2s Hold)
    focus: Core braced, 2s Pause am Ende
    sets:
      - completed: true
        reps: 8
        weight_raw: 80
        unit: kg
        variant: T
        raw: '- [x] 8  at  80 kg (T)'
    notes:
      - Cue: drive knees out
cardio: []                  # optional, strukturierte Cardio-Blöcke
recovery:                   # optionale Felder für Schlaf/Soreness etc.
  sleep_quality: null
  soreness_notes: ''
general_notes:
  - Zusätzliche Beobachtungen
raw_log: ''                 # Optionales Freitext-Backup
```

**Zulässige `type`-Slugs**: `push`, `pull`, `lower-body`, `cardio`, `active-recovery`, `mixed-training`, `glutes-lower-power`, `rest-day-sick`, `phase-plan-start-documentation` (nur für Snapshots in `plans/`). Erweiterungen bitte in `docs/project_overview.md` dokumentieren.

### Tagging-Regeln
- `legacy`: Einträge aus Altbestand
- `current-plan`: Sessions im aktiven Plan (`plans/`)
- Zusätzliche Tags: Fokusmuskeln (`glutes`, `arms`), Tagesbesonderheiten (`deload`, `travel`)

## Ernährung & Gesundheit
- **Ernährung**: `data/nutrition/2025/*.json` nach Template `docs/templates/nutrition_day_template.json`
  - Pflichtfelder: `date`, `plan_type`, `energy_target_kcal`, `macronutrient_targets_g`
  - `meals`: geordnete Liste (z.B. `pre_workout`, `post_workout`, `dinner`)
- **Body Measurements**: Markdown (`data/health/body_measurements_2025.md`) mit Tabellen, ISO-Datum in Kopfzeilen

## Reviews & Analytics
- Review-Skripte: `analytics/generate_reviews.py`
  - Beispiele:
    - `analytics/generate_reviews.py --week 2025-W38 --output reviews/weekly/2025-W38.yaml`
    - `analytics/generate_reviews.py --month 2025-09 --output reviews/monthly/2025-09.yaml`
    - `analytics/generate_reviews.py --quarter 2025-Q3 --output reviews/quarterly/2025-Q3.yaml`
- Output liefert strukturierte Trainer-Sichten:
  - `summary` (Headline & Kontext)
  - `metrics` (Sessions, Sets, Completion, Dauer)
  - `adherence` (Trainingstage vs. Zeitraum, Sessions pro Woche)
  - `distribution` (Typen & Plan-Anteile)
  - `flags` (automatisch generierte Warnungen)
  - `observations` & `decisions` (vom Coach zu ergänzen)
- Weitere Analysen bitte in `analytics/README.md` dokumentieren (TODO).

## Planmodule
- **Decision Log**: `plans/decision_log.md` → historische Entscheidungen, Verletzungsverläufe
- **Session-Library**: `plans/phases/phase_2025_sessions.yaml`
- **Phasen-Metadaten**: `plans/phases/phase_2025_phase_plan.yaml` (Weeks, Volume, RIR, Modifikationen)
- **Ernährung**: `plans/nutrition/carb_cycling_schema.yaml`
- **Snapshots**: Planstarts & Revisionen (`plans/snapshots/*.md`)
- Neuer Plan? → passende Session- & Phase-Dateien anlegen, Wochenplan in `plans/weekly/` erstellen

## Workflow: Neue Trainingswoche
1. **Session anlegen**: Template kopieren (`docs/templates/training_session_template.yaml`) → `data/training/<jahr>/YYYY-MM-DD-<slug>.yaml` ausfüllen
2. **Index aktualisieren**: `python scripts/convert_training_logs.py` nur nötig bei Legacy-Import; neue Sessions manuell ins `data/training/index.json` einpflegen oder kleines Skript ergänzen (TODO)
3. **Ernährung**: Tagesdaten im passenden JSON festhalten (optional Link in Session `general_notes`)
4. **Health Logs**: Werte in `data/health/*.csv` anhängen
5. **Review**: Am Ende der Woche `generate_reviews.py` ausführen und anschließend `summary`, `observations`, `flags` (falls nötig) sowie `decisions` ausformulieren
6. **Plan-Abgleich**: Anpassungen im aktiven Plan (`plans/`) dokumentieren

## Legacy-Daten
- Original-TXT-Dateien verbleiben in `legacy/raw_training_logs/2025_Training_Files/`
- Alte Freitext-Archive liegen unter `legacy/archive_notes/`
- Plan-Start-Dokumente & vergleichbare Meta-Notes → `plans/snapshots/`
- Bei zukünftigen Migrationen stets das YAML-Schema oben befüllen und Differenzen dokumentieren

## Qualitätssicherung (TODO-Liste)
- [ ] Automatischer Linter für Trainings-YAMLs (Schema-Validierung)
- [ ] Tests für `analytics/generate_reviews.py`
- [ ] Skript zum Update von `data/training/index.json` bei manuellen Ergänzungen
