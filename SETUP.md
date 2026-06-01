# weekcoach - Setup & Onboarding

## Was passiert hier?
Dieses Repo ist ein leeres Coaching-System.
Der Onboarding-Prompt befuellt es vollstaendig mit deinen Daten.
Du kannst entweder ein paar Fragen beantworten oder dem Agenten
alles geben, was du hast: E-Mails, alte Plaene, Exporte, Logs,
Notizen, Health-Kontext, Supplements und Trainingshistorie.
Der Agent extrahiert daraus die relevanten Muster, fragt nur
fehlende Punkte nach und erstellt die Konfigurationsdateien.

## Voraussetzungen
- Dieses Repo lokal geklont
- Ein LLM/AI-Tool deiner Wahl: ChatGPT, Claude, Codex, Cursor, Gemini, Mistral oder ein lokales Modell
- Ideal: Das Tool kann direkt im Repo lesen und schreiben. Alternativ kopierst du die generierten Dateien manuell ins Repo.

## Start
Oeffne `ONBOARDING.md` und fuehre den Prompt in deinem LLM aus.
Wenn dein Tool direkt im Repo arbeitet, kann es die Dateien selbst erstellen.
Wenn du ein Chat-only Tool nutzt, lasse dir die Ziel-Dateien ausgeben und kopiere sie manuell ins Repo.

Du hast zwei Wege:
- **Guided Setup**: Der Agent stellt dir strukturierte Fragen.
- **Data Dump**: Du wirfst alles rein, der Agent sortiert und verdichtet.
