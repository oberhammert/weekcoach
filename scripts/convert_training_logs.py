import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "legacy" / "raw_training_logs" / "2025_Training_Files"
OUT_DIR = ROOT / "data" / "training" / "2025"
INDEX_PATH = ROOT / "data" / "training" / "index.json"

SET_PATTERN = re.compile(
    r"- \[(?P<done>[xX\s])\]\s*"  # checkbox
    r"(?P<reps>\d+)?\s*(?:Wdh|Wdhs|Reps|reps)?"  # reps optional text
    r"\s* at \s*"  # separator
    r"(?P<weight>[-–]?\s*[\d.,]+)?"  # weight number possibly prefixed by dash for missing
    r"\s*(?P<unit>kg|lbs|Kg|KG|%)?"  # unit optional
    r"\s*(?:\((?P<variant>[^)]+)\))?"  # variant like (T/B)
    , re.IGNORECASE
)

DURATION_PATTERN = re.compile(r"(?P<num>\d+)", re.IGNORECASE)


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


def parse_header(lines):
    header = {}
    for line in lines:
        if line.startswith("Date:"):
            header["date"] = line.split(":", 1)[1].strip()
        elif line.startswith("Day:"):
            header["day"] = line.split(":", 1)[1].strip()
        elif line.startswith("Type:"):
            header["type_label"] = line.split(":", 1)[1].strip()
        elif line.startswith("Plan:"):
            header["plan_label"] = line.split(":", 1)[1].strip()
        elif line.startswith("Duration Target:"):
            duration_raw = line.split(":", 1)[1].strip()
            match = DURATION_PATTERN.search(duration_raw)
            header["duration_target_min"] = int(match.group("num")) if match else None
            header["duration_target_label"] = duration_raw
    return header


def parse_body(body: str):
    exercises = []
    general_notes = []
    current = None

    for raw_line in body.splitlines():
        line = raw_line.rstrip()
        stripped = line.strip()
        if not stripped:
            continue

        # bullet set lines
        if stripped.startswith("-"):
            if current is None:
                general_notes.append(stripped)
                continue
            set_match = SET_PATTERN.match(stripped)
            if set_match and (set_match.group("reps") or set_match.group("weight")):
                sets_entry = {
                    "completed": set_match.group("done").lower() == "x",
                    "reps": int(set_match.group("reps")) if set_match.group("reps") else None,
                    "weight_raw": (set_match.group("weight") or "").strip() or None,
                    "unit": set_match.group("unit").lower() if set_match.group("unit") else None,
                    "variant": set_match.group("variant") or None,
                    "raw": stripped,
                }
                current["sets"].append(sets_entry)
            else:
                current["notes"].append(stripped)
            continue

        # identify exercise header with dash or colon
        match_dash = re.match(r"^(.+?)\s+[–-]\s+(.+)$", stripped)
        match_colon = re.match(r"^(.+?):$", stripped)

        if match_dash or match_colon:
            if match_dash:
                name, description = match_dash.group(1).strip(), match_dash.group(2).strip()
            else:
                name, description = match_colon.group(1).strip(), ""
            current = {
                "name": name,
                "focus": description or None,
                "sets": [],
                "notes": [],
            }
            exercises.append(current)
            continue

        # treat standalone lines as new exercise headers when not within context
        if current is None and stripped:
            name, _, focus = stripped.partition("(")
            focus = focus.rstrip(")") if focus else ""
            current = {
                "name": name.strip(),
                "focus": focus.strip() or None,
                "sets": [],
                "notes": [],
            }
            exercises.append(current)
            continue

        # default: append to notes
        if current is not None:
            current["notes"].append(stripped)
        else:
            general_notes.append(stripped)

    # clean empty notes
    for exercise in exercises:
        if not exercise["notes"]:
            exercise.pop("notes")
        if not exercise["sets"]:
            exercise.pop("sets")
        if exercise.get("focus") is None:
            exercise.pop("focus")

    return exercises, general_notes


def convert_file(path: Path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines:
        raise ValueError(f"Empty file: {path}")

    if lines[0].strip() != "=== TRAINING SESSION ===":
        raise ValueError(f"Unexpected header start in {path}")

    try:
        header_end = next(
            idx for idx, line in enumerate(lines[1:], start=1) if line.strip() == "==="
        )
    except StopIteration as exc:
        raise ValueError(f"Missing header terminator in {path}") from exc

    header_lines = [line.strip() for line in lines[1:header_end] if line.strip()]
    header = parse_header(header_lines)

    body = "\n".join(lines[header_end + 1 :]).strip()
    exercises, general_notes = parse_body(body)

    type_label = header.get("type_label") or "Unknown"
    plan_label = header.get("plan_label") or "Unknown"

    record = {
        "date": header.get("date"),
        "day": header.get("day"),
        "type_label": type_label,
        "type": slugify(type_label) or None,
        "plan_label": plan_label,
        "plan": slugify(plan_label) or None,
        "duration_target_min": header.get("duration_target_min"),
        "duration_target_label": header.get("duration_target_label"),
        "status": "logged",
        "source_file": str(path.relative_to(ROOT)),
    }

    tags = set()
    plan_slug = record.get("plan") or ""
    if "legacy" in plan_slug:
        tags.add("legacy")
    if "current-training-plan" in plan_slug or plan_slug.startswith("phase"):
        tags.add("current-plan")
    type_slug = record.get("type") or ""
    if type_slug:
        tags.add(type_slug)
    if tags:
        record["tags"] = sorted(tags)
    if exercises:
        record["exercises"] = exercises
    if general_notes:
        record["general_notes"] = general_notes
    record["raw_log"] = body
    if record["type"] == "phase-plan-start-documentation":
        return None
    return record


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = []

    for txt_path in sorted(RAW_DIR.glob("*.txt")):
        record = convert_file(txt_path)
        if record is None:
            continue
        slug = slugify(txt_path.stem)
        out_path = OUT_DIR / f"{slug}.yaml"
        with out_path.open("w", encoding="utf-8") as fh:
            yaml.safe_dump(record, fh, sort_keys=False, allow_unicode=True)
        records.append({
            "date": record.get("date"),
            "type": record.get("type"),
            "plan": record.get("plan"),
            "file": str(out_path.relative_to(ROOT)),
            "source": record.get("source_file"),
        })

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "generated_from": str(RAW_DIR.relative_to(ROOT)),
        "entries": records,
    }
    with INDEX_PATH.open("w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
