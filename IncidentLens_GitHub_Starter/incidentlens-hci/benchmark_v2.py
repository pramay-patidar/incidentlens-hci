
import csv
import json
from pathlib import Path
from time import perf_counter
from datetime import datetime
from app import load_incidents
from ai_engine_v2 import analyze_incident, MODEL

incidents = load_incidents(
    Path(__file__).parent / "data" / "test_incidents.json"
)
results = []

for incident in incidents:
    print(f"\nAnalyzing {incident['id']}...")
    start = perf_counter()

    row = {
        "incident_id": incident["id"],
        "model": MODEL,
        "expected_cause": incident["ground_truth"],
        "predicted_cause": "",
        "category": incident["category"],
        "difficulty": incident["difficulty"],
        "correct": 0,
        "evidence_valid": 0,
        "evidence_ids": "",
        "explanation": "",
        "uncertainty": "",
        "latency_seconds": 0,
        "status": "failed",
        "error": ""
    }

    try:
        prediction = analyze_incident(incident)

        valid_ids = {
            log["id"] for log in incident["logs"]
        }

        evidence = prediction["evidence_ids"]

        row.update({
            "predicted_cause": prediction["cause"],
            "correct": int(
                prediction["cause"] ==
                incident["ground_truth"]
            ),
            "evidence_valid": int(
                bool(evidence) and
                all(e in valid_ids for e in evidence)
            ),
            "evidence_ids": json.dumps(evidence),
            "explanation": prediction["explanation"],
            "uncertainty": prediction["uncertainty"],
            "status": "success"
        })

    except Exception as e:
        row["error"] = str(e)

    row["latency_seconds"] = round(
        perf_counter() - start, 2
    )

    results.append(row)

    print("Expected:", row["expected_cause"])
    print("Predicted:", row["predicted_cause"])
    print("Correct:", row["correct"])
    print("Time:", row["latency_seconds"], "seconds")

# Save benchmark results
folder = Path("results")
folder.mkdir(exist_ok=True)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = folder / f"v2_test_benchmark_{timestamp}.csv"

with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=list(results[0].keys())
    )
    writer.writeheader()
    writer.writerows(results)

total = len(results)
correct = sum(r["correct"] for r in results)
successful = sum(r["status"] == "success" for r in results)

print("\n--- BENCHMARK SUMMARY ---")
print("Model:", MODEL)
print("Total incidents:", total)
print("Successful responses:", successful)
print("Correct diagnoses:", correct)
print(f"Overall accuracy: {correct / total * 100:.2f}%")
print("Results saved to:", filename)
