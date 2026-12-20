"""Run frozen V1 and V2 on the same new synthetic challenge set.

Requires a running local Ollama and the two existing AI engine files.
No participants, real bank logs, or API keys are used.
"""
import csv
import json
from datetime import datetime
from pathlib import Path
from statistics import mean
from time import perf_counter
import ai_engine as v1
import ai_engine_v2 as v2
from app import load_incidents

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "final_incidents.json"

FIELDS = [
    "incident_id", "category", "difficulty", "version", "model",
    "expected_cause", "predicted_cause", "correct", "evidence_valid",
    "evidence_ids", "reference_evidence_ids", "reference_hits",
    "reference_total", "explanation", "uncertainty",
    "latency_seconds", "status", "error"
]


def run_case(case, version, engine):
    reference = set(case["reference_evidence_ids"])
    valid_ids = {log["id"] for log in case["logs"]}
    row = {
        "incident_id": case["id"],
        "category": case["category"],
        "difficulty": case["difficulty"],
        "version": version,
        "model": engine.MODEL,
        "expected_cause": case["ground_truth"],
        "predicted_cause": "",
        "correct": 0,
        "evidence_valid": 0,
        "evidence_ids": "[]",
        "reference_evidence_ids": json.dumps(sorted(reference)),
        "reference_hits": 0,
        "reference_total": len(reference),
        "explanation": "",
        "uncertainty": "",
        "latency_seconds": 0,
        "status": "failed",
        "error": ""
    }
    start = perf_counter()
    try:
        response = engine.analyze_incident(case)
        ids = response["evidence_ids"]
        if not isinstance(ids, list) or not ids or not all(
            isinstance(i, str) and i in valid_ids for i in ids
        ):
            raise ValueError("Invalid evidence IDs")
        if response["cause"] not in case["options"]:
            raise ValueError("Invalid cause")
        if not all(isinstance(response[k], str) for k in ("explanation", "uncertainty")):
            raise ValueError("Invalid explanation or uncertainty")
        row.update(
            predicted_cause=response["cause"],
            correct=int(response["cause"] == case["ground_truth"]),
            evidence_valid=1,
            evidence_ids=json.dumps(ids),
            reference_hits=len(set(ids) & reference),
            explanation=response["explanation"],
            uncertainty=response["uncertainty"],
            status="success"
        )
    except Exception as exc:
        row["error"] = str(exc)
    row["latency_seconds"] = round(perf_counter() - start, 2)
    return row


def summarize(rows):
    for version in ("V1", "V2"):
        subset = [r for r in rows if r["version"] == version]
        print(f"\n{version} — {subset[0]['model']}")
        for name in ("all", "diagnosable", "ambiguous"):
            group = subset if name == "all" else [
                r for r in subset if r["difficulty"] == name
            ]
            correct = sum(r["correct"] for r in group)
            print(f"  {name}: {correct}/{len(group)} ({correct / len(group):.1%})")
        print(f"  successful: {sum(r['status']=='success' for r in subset)}/{len(subset)}")
        print(f"  mean end-to-end seconds: {mean(r['latency_seconds'] for r in subset):.2f}")


def main():
    cases = load_incidents(DATA)
    if len(cases) != 12:
        raise ValueError("Expected the 12-case final challenge set")
    if v1.MODEL != v2.MODEL:
        raise ValueError("Keep the same model for both prompts")
    out_dir = ROOT / "results"
    out_dir.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    path = out_dir / f"final_benchmark_{stamp}.csv"
    rows = []
    with path.open("x", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        for idx, case in enumerate(cases):
            # Alternate first-run order to reduce systematic warm-up bias.
            engines = [("V1", v1), ("V2", v2)]
            if idx % 2:
                engines.reverse()
            for version, engine in engines:
                row = run_case(case, version, engine)
                rows.append(row)
                writer.writerow(row)
                fh.flush()
                print(
                    f"{case['id']} {version}: {row['status']} | "
                    f"{row['predicted_cause']} | {row['latency_seconds']} s",
                    flush=True
                )
    summarize(rows)
    print("\nResults saved to:", path)


if __name__ == "__main__":
    main()
