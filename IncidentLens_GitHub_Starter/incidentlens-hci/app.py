"""Offline IncidentLens teaching demo. No LLM API or real data used."""
import json
from pathlib import Path
from time import monotonic

DATA = Path(__file__).resolve().parent / "data" / "incidents.json"

def load_incidents(path=DATA):
    """Load and validate the synthetic dataset."""
    cases = json.loads(Path(path).read_text(encoding="utf-8"))
    case_ids = set()
    for case in cases:
        if case["id"] in case_ids:
            raise ValueError("Duplicate incident ID")
        case_ids.add(case["id"])
        line_ids = [line["id"] for line in case["logs"]]
        if len(line_ids) != len(set(line_ids)):
            raise ValueError("Duplicate log line ID")
        options = case["options"]
        suggestion = case["mock_recommendation"]
        if case["ground_truth"] not in options or suggestion["cause"] not in options:
            raise ValueError("Cause must be one of the options")
        if not suggestion["evidence_ids"] or not set(suggestion["evidence_ids"]).issubset(line_ids):
            raise ValueError("Evidence references an unknown log ID")
    return cases

def visible_case(case, condition):
    """Return only content visible to a reviewer, never the answer key."""
    if condition not in ("A", "B", "C"):
        raise ValueError("Condition must be A, B or C")
    output = {k: case[k] for k in ("id", "title", "options", "logs")}
    if condition in ("B", "C"):
        suggestion = case["mock_recommendation"]
        output["recommendation"] = suggestion["cause"]
    if condition == "C":
        output["evidence_ids"] = suggestion["evidence_ids"]
        output["explanation"] = suggestion["explanation"]
    return output

def score_diagnosis(case, answer):
    return answer == case["ground_truth"]

def main():
    cases = load_incidents()
    print("IncidentLens | OFFLINE SCRIPTED DEMO (not real AI or a research study)")
    for i, case in enumerate(cases, 1):
        print(f"{i}. {case['title']}")
    try:
        number = int(input("Select an incident number: "))
        if not 1 <= number <= len(cases):
            raise ValueError
        case = cases[number-1]
        condition = input("Condition A (logs), B (suggestion), C (evidence): ").strip().upper()
        view = visible_case(case, condition)
    except (ValueError, IndexError):
        print("Invalid selection.")
        return
    print("\nIncident:", view["title"])
    for line in view["logs"]:
        print(f"{line['id']}: {line['text']}")
    if "recommendation" in view:
        print("\nSIMULATED suggestion:", view["recommendation"])
    if "evidence_ids" in view:
        print("Cited IDs:", ", ".join(view["evidence_ids"]))
        print("Simulated explanation:", view["explanation"])
    print("\nChoose a diagnosis:")
    for i, option in enumerate(view["options"], 1):
        print(f"{i}. {option}")
    start = monotonic()  # Practice timer only; final study needs a unified timing policy.
    try:
        number = int(input("Your choice: "))
        if not 1 <= number <= len(view["options"]):
            raise ValueError
        answer = view["options"][number-1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return
    print("Correct!" if score_diagnosis(case, answer) else "Not correct.")
    print("Ground truth:", case["ground_truth"])
    print(f"Practice answer time: {monotonic()-start:.1f} s")
    print("No participant data saved; this is a learning exercise.")

if __name__ == "__main__":
    main()
