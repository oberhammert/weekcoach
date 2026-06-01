#!/usr/bin/env python3
"""
Erstellt eine Apple Note aus einer Wochenplan-Markdown-Datei.

Usage:

Oder aus Claude Code:
    python3 scripts/create_apple_note.py <plan_path> <note_title>

HTML-Regeln:
- Tag-Header + Übungsname → <b>text</b>
- Einzelne Sätze → <p>text</p> (kein Checkbox, plain text)
- Satznummern bei Pyramiden: "(1. Satz)" / "(2. Satz)"
- Kommentare/Notizen → <p><i>text</i></p>
- Leerzeile → <br>
- Einfache Anführungszeichen für HTML-Attribute (nie doppelte)
"""

import sys
import re
import subprocess
import tempfile


def md_to_html(md_text: str) -> str:
    """Konvertiert den Wochenplan-Markdown in Apple-Notes-kompatibles HTML."""
    lines = md_text.strip().split('\n')
    html_parts = []
    in_plan = False  # Skip header bis erste Tages-Überschrift

    for line in lines:
        stripped = line.strip()

        # Tages-Überschrift (## Montag 07.04 – ...)
        if re.match(r'^##\s+(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)\s', stripped):
            in_plan = True
            title = stripped.lstrip('#').strip()
            html_parts.append(f"<p>---</p><b>{title}</b><br>")
            continue

        if not in_plan:
            continue

        # Abschnitts-Header (## VOLUME-CHECK etc.) → Stopp
        if stripped.startswith('## ') and not re.match(r'^##\s+(Montag|Dienstag|Mittwoch|Donnerstag|Freitag|Samstag|Sonntag)\s', stripped):
            break

        # Trennlinie
        if stripped == '---':
            continue

        # Leerzeile
        if not stripped:
            html_parts.append('<br>')
            continue

        if stripped.startswith('💉'):
            html_parts.append(f"<p><i>{stripped}</i></p>")
            continue

        # Übungsname (Zeile die mit Grossbuchstabe beginnt und Pause enthält oder bekannte Übung ist)
        if re.match(r'^(Incline|Flat|Barbell|Cable|DB |SM |Seated|Standing|Lat |Hip |Leg |SUPERSET|Stomach|Deadlift|Reverse|Hammer|Straight|Zone)', stripped):
            # Wenn "Pause:" in der Zeile → Übung mit Pause
            if 'Pause:' in stripped:
                name, pause = stripped.split('Pause:', 1)
                html_parts.append(f"<b>{name.strip()}</b> – Pause: {pause.strip()}<br>")
            else:
                html_parts.append(f"<b>{stripped}</b><br>")
            continue

        # Pause-Zeile separat
        if stripped.startswith('Pause:'):
            html_parts.append(f"<p>{stripped}</p>")
            continue

        # Satz-Zeile (beginnt mit Zahl oder enthält  at  oder ×)
        if re.match(r'^\d+[\sx at ]', stripped) or ' at ' in stripped:
            html_parts.append(f"<p>{stripped}</p>")
            continue

        # Kursive Notiz (beginnt mit W oder * oder Fokus oder Fallback oder Konsolidieren oder Direkt)
        if re.match(r'^(W\d|⚠️|\*|Fokus|Fallback|Konsolidier|Direkt|Wenn|Mind|Ziel|Nach )', stripped):
            html_parts.append(f"<p><i>{stripped}</i></p>")
            continue

        # Cardio-Zeile
        if re.match(r'^(Cardio|Zone-2|TOTAL)', stripped):
            html_parts.append(f"<p><i>{stripped}</i></p>")
            continue

        # Alles andere als normaler Text
        html_parts.append(f"<p>{stripped}</p>")

    return ''.join(html_parts)


def create_note(title: str, html_body: str):
    """Erstellt eine Apple Note via AppleScript."""
    with tempfile.NamedTemporaryFile(mode='w', suffix='.html', delete=False, encoding='utf-8') as f:
        f.write(html_body)
        tmp_path = f.name

    # Einfache Anführungszeichen im AppleScript, doppelte vermeiden
    script = f'''tell application "Notes"
    set noteBody to read POSIX file "{tmp_path}" as <<class utf8>>
    make new note with properties {{name:"{title}", body:noteBody}}
end tell'''

    # « und » müssen als Raw-Bytes für osascript
    script = script.replace('<<class utf8>>', '\u00ABclass utf8\u00BB')

    result = subprocess.run(['osascript', '-e', script], capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Fehler: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"Apple Note erstellt: {title}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python3 create_apple_note.py <plan.md> <note_title>")
        sys.exit(1)

    plan_path = sys.argv[1]
    note_title = sys.argv[2]

    with open(plan_path, 'r', encoding='utf-8') as f:
        md_text = f.read()

    html_body = md_to_html(md_text)
    create_note(note_title, html_body)


if __name__ == '__main__':
    main()
