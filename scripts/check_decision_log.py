#!/usr/bin/env python3
"""Check if decision log items are reflected in actual plans and session files.

Usage:
    python scripts/check_decision_log.py
    python scripts/check_decision_log.py --verbose
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Dict, List, Any

ROOT = Path(__file__).resolve().parents[1]
CURRENT_PLAN_PATH = ROOT / "plans" / "decision_log.md"
SESSIONS_PATH = ROOT / "plans" / "phases" / "phase_2025_sessions.yaml"
PHASES_PATH = ROOT / "plans" / "phases" / "phase_2025_phase_plan.yaml"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", "-v", action="store_true", help="Show detailed checks")
    return parser.parse_args()


def parse_decision_log(plan_content: str) -> List[Dict[str, Any]]:
    """Extract decision log items from current_plan.md."""
    pattern = r"^- \[([ x])\] (.+)$"
    decisions = []

    in_decision_section = False
    for i, line in enumerate(plan_content.split('\n'), 1):
        # Detect Decision Log section
        if "## Decision Log" in line or "## Coach Notes" in line:
            in_decision_section = True
            continue

        # Stop at next major section
        if in_decision_section and line.startswith("## ") and "Decision" not in line:
            break

        if in_decision_section:
            match = re.match(pattern, line)
            if match:
                decisions.append({
                    'checked': match.group(1) == 'x',
                    'text': match.group(2),
                    'line_number': i
                })

    return decisions


def check_exercise_removal(decision_text: str, verbose: bool = False) -> Dict[str, Any]:
    """Check if exercises marked for removal are actually removed."""
    result = {
        "decision": decision_text,
        "status": "unknown",
        "details": [],
    }

    # Keywords indicating removal
    removal_keywords = ["entfernt", "pausiert", "removed", "paused", "❌", "ersetzt", "replaced"]
    if not any(kw in decision_text.lower() for kw in removal_keywords):
        return result

    # Extract exercise names (look for capitalized words)
    exercise_candidates = []

    # Common exercise patterns
    exercise_patterns = [
        r"Bulgarian Split Squat",
        r"Incline Press",
        r"Cable Curl",
        r"Close-Grip Bench",
        r"Leg Curl",
        r"Leg Extension",
    ]

    for pattern in exercise_patterns:
        if re.search(pattern, decision_text, re.IGNORECASE):
            exercise_candidates.append(pattern)

    if not exercise_candidates:
        result["status"] = "no_exercise_identified"
        return result

    # Check if exercises still exist in session files
    sessions_content = ""
    if SESSIONS_PATH.exists():
        sessions_content = SESSIONS_PATH.read_text(encoding="utf-8")

    for exercise in exercise_candidates:
        if exercise.lower() in sessions_content.lower():
            result["status"] = "INCONSISTENCY"
            result["details"].append(
                f"⚠️ '{exercise}' marked as removed/paused but still found in {SESSIONS_PATH.name}"
            )
        else:
            result["status"] = "OK" if result["status"] != "INCONSISTENCY" else result["status"]
            if verbose:
                result["details"].append(f"✅ '{exercise}' correctly removed from session library")

    return result


def check_volume_update(decision_text: str, current_plan: str, verbose: bool = False) -> Dict[str, Any]:
    """Check if volume adjustments are reflected in plan."""
    result = {
        "decision": decision_text,
        "status": "unknown",
        "details": [],
    }

    # Keywords indicating volume change
    volume_keywords = ["volumen", "volume", "sätze", "sets", "+1 satz", "-2 sätze"]
    if not any(kw in decision_text.lower() for kw in volume_keywords):
        return result

    # Extract volume numbers from decision
    volume_match = re.search(r'(\d+)\s*sets?', decision_text.lower())
    if volume_match:
        target_volume = int(volume_match.group(1))

        # Check if this number appears in current plan
        plan_volume_match = re.search(r'(\d+)\s+[Ss]ets', current_plan)
        if plan_volume_match:
            plan_volume = int(plan_volume_match.group(1))

            if abs(plan_volume - target_volume) > 10:
                result["status"] = "WARNING"
                result["details"].append(
                    f"⚠️ Decision mentions {target_volume} sets, but plan shows {plan_volume} sets. "
                    f"Gap: {abs(plan_volume - target_volume)} sets."
                )
            else:
                result["status"] = "OK"
                if verbose:
                    result["details"].append(f"✅ Volume aligned: ~{plan_volume} sets")

    return result


def check_phase_transition(decision_text: str, current_plan: str, verbose: bool = False) -> Dict[str, Any]:
    """Check if phase transition decisions are reflected."""
    result = {
        "decision": decision_text,
        "status": "unknown",
        "details": [],
    }

    # Keywords for phase transition
    phase_keywords = ["phase 2", "phase 1", "transition", "übergang", "extend", "verlänger"]
    if not any(kw in decision_text.lower() for kw in phase_keywords):
        return result

    # Extract phase from decision
    phase_match = re.search(r'[Pp]hase\s*(\d+)', decision_text)
    if phase_match:
        decision_phase = phase_match.group(1)

        # Check current plan phase
        plan_phase_match = re.search(r'[Aa]ctive [Pp]hase[:\s]+.*?[Pp]hase\s*(\d+)', current_plan)
        if plan_phase_match:
            current_phase = plan_phase_match.group(1)

            if decision_phase != current_phase:
                # Check if it's a "delay" or "extend" decision
                if any(kw in decision_text.lower() for kw in ["delay", "extend", "verlänger", "verzöger"]):
                    result["status"] = "INFO"
                    result["details"].append(
                        f"ℹ️ Decision mentions Phase {decision_phase}, current plan is Phase {current_phase}. "
                        f"Appears to be intentional delay/extension."
                    )
                else:
                    result["status"] = "INCONSISTENCY"
                    result["details"].append(
                        f"⚠️ Decision indicates Phase {decision_phase} transition, but plan shows Phase {current_phase}."
                    )
            else:
                result["status"] = "OK"
                if verbose:
                    result["details"].append(f"✅ Phase {current_phase} aligned with decision")

    return result


def check_all_decisions(verbose: bool = False) -> List[Dict[str, Any]]:
    """Run all decision checks."""
    if not CURRENT_PLAN_PATH.exists():
        return [{
            "status": "ERROR",
            "details": [f"❌ Current plan not found: {CURRENT_PLAN_PATH}"]
        }]

    plan_content = CURRENT_PLAN_PATH.read_text(encoding="utf-8")
    decisions = parse_decision_log(plan_content)

    if not decisions:
        return [{
            "status": "WARNING",
            "details": ["⚠️ No decision log items found in current_plan.md"]
        }]

    results = []

    # Focus on unchecked decisions (active items)
    unchecked_decisions = [d for d in decisions if not d['checked']]

    for decision in unchecked_decisions:
        decision_text = decision['text']

        # Run all checks
        checks = [
            check_exercise_removal(decision_text, verbose),
            check_volume_update(decision_text, plan_content, verbose),
            check_phase_transition(decision_text, plan_content, verbose),
        ]

        # Collect results with actual findings
        for check in checks:
            if check["status"] != "unknown" and (check["details"] or verbose):
                results.append(check)

    return results


def print_summary(results: List[Dict[str, Any]]) -> None:
    """Print formatted summary of results."""
    if not results:
        print("✅ No decision log inconsistencies found.")
        return

    print("\n" + "=" * 80)
    print("DECISION LOG CONSISTENCY CHECK")
    print("=" * 80 + "\n")

    inconsistencies = [r for r in results if r["status"] in ["INCONSISTENCY", "WARNING"]]
    ok_items = [r for r in results if r["status"] == "OK"]
    info_items = [r for r in results if r["status"] == "INFO"]

    if inconsistencies:
        print(f"⚠️  {len(inconsistencies)} INCONSISTENCIES FOUND:\n")
        for result in inconsistencies:
            print(f"Decision: {result['decision']}")
            for detail in result["details"]:
                print(f"  {detail}")
            print()

    if info_items:
        print(f"ℹ️  {len(info_items)} INFORMATIONAL ITEMS:\n")
        for result in info_items:
            print(f"Decision: {result['decision']}")
            for detail in result["details"]:
                print(f"  {detail}")
            print()

    if ok_items:
        print(f"✅ {len(ok_items)} decisions correctly implemented\n")

    print("=" * 80)
    print("\nRECOMMENDATIONS:")
    if inconsistencies:
        print("1. Review flagged decisions and either:")
        print("   - Update plan files to reflect decisions")
        print("   - Update decision log if decisions changed")
        print("   - Mark decisions as [x] completed if already actioned")
    else:
        print("✅ All checked decisions appear consistent with plan files.")


def main() -> None:
    args = parse_args()

    results = check_all_decisions(verbose=args.verbose)
    print_summary(results)


if __name__ == "__main__":
    main()
