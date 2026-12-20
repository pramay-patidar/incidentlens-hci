# IncidentLens — Human-Centered AI for Banking IT Incident Diagnosis

**A local, interactive prototype and scenario-based technical evaluation**  
Pramay Patidar · December 2026

## Motivation

From my experience in banking technology and production support, incident diagnosis often involves reconstructing events from multiple logs under time pressure. An AI suggestion may be useful, but a plausible explanation is not necessarily a correct one. I built IncidentLens to explore how a decision-support interface can make AI recommendations inspectable and leave the final decision with the analyst.

## What the prototype does

| Mode | Information shown | Analyst controls |
| --- | --- | --- |
| A — Traditional | Synthetic system logs | Independently diagnose or investigate further |
| B — AI-assisted | Logs and an unverified AI suggestion | Accept, override, or investigate further |
| C — Explainable AI | Same logs and recommendation, cited entries, explanation and model-reported uncertainty | Accept, override, or investigate further |

B and C reuse the same model response for the selected case and prompt in a Streamlit session. C highlights cited log entries by ID, not by whether the claim is factually correct. The interface does not run any remediation or connect to operational systems.

The starter scenarios also support an explicitly labeled scripted practice mode with intentionally incorrect recommendations. This mode is separate from live AI evaluation.

## Technical implementation

- Python and Streamlit for the interactive interface.
- Local Ollama inference using Qwen2.5 3B Instruct.
- Structured JSON output: suggested diagnosis, cited log IDs, explanation and uncertainty.
- Two frozen prompt versions: V1 (original) and V2 (revised evidence and abstention instructions).
- 48 synthetic scenarios: 6 starter, 30 development and 12 fresh final-validation cases.
- Human decision controls with explicit log-review confirmation, and a request for additional evidence when deferring.

Workflow: synthetic incident logs → local model → output validation → recommendation and evidence display → analyst decision. The reference diagnosis and evidence labels are not included in the live prompt.

## Evaluation

The evaluation measures the model, not human performance. The final 12 scenarios were separate from the 30 used during prompt iteration.

| Metric | V1 | V2 |
| --- | ---: | ---: |
| Development accuracy (30 cases) | 22/30 (73.3%) | 23/30 (76.7%) |
| Final accuracy (12 cases) | 7/12 (58.3%) | 7/12 (58.3%) |
| Final diagnosable cases | 6/6 (100%) | 6/6 (100%) |
| Final correct abstention | 1/6 (16.7%) | 1/6 (16.7%) |
| Final responses with valid cited log IDs | 12/12 (100%) | 12/12 (100%) |
| Final reference evidence coverage | 27/50 (54%) | 28/50 (56%) |
| Final mean model-call latency | 8.75 s | 10.03 s |

The revised prompt improved development accuracy by one case, but did not improve accuracy on the final set. Both versions correctly identified every diagnosable final case yet gave a specific diagnosis on five of six insufficient-evidence cases. This motivates visible uncertainty, inspectable evidence and analyst control rather than reliance on an AI recommendation alone. Valid citations do not establish factual support.

See the [evaluation report](docs/EVALUATION_REPORT.md), [HCI design notes](docs/HCI_DESIGN.md), [data provenance](data/README.md) and [raw benchmark CSVs](results/).

## Run locally

Requirements: Python 3.10 or newer; Ollama installed and running for live model mode. No API key or paid cloud API is required. The dependency file lists the two direct Python dependencies; exact versions used for the original developer run were not recorded.

From the repository directory on macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull qwen2.5:3b-instruct
python -m streamlit run dashboard_final.py
```

If the Ollama daemon is not running, start the Ollama application or use `ollama serve` in a separate terminal. Traditional and scripted practice modes do not require live inference.

To run the starter data/logic tests:

```bash
python -m unittest discover -s tests -v
```

To repeat the 12-case paired final benchmark with both prompts:

```bash
python benchmark_final.py
```

Results are written as a timestamped CSV under `results/`. Local hardware, Ollama/model versions and run conditions can affect timing and outputs.

## Demonstration walkthrough

1. Open the starter dataset in Traditional mode and diagnose a case independently.
2. Select Explainable AI and generate a live Ollama recommendation. Inspect the cited logs and uncertainty.
3. Choose scripted practice with INC-003. Override the intentionally incorrect scheduler-outage suggestion with the missing-input-file diagnosis.
4. Select a final benchmark scenario and choose Investigate further, recording what evidence would be needed.

## Scope and limitations

This project is a learning and research-oriented prototype, not a production banking system. All scenarios are synthetic and their reference labels were constructed with AI assistance, not independently verified by multiple annotators. The benchmark is small, constrained to listed cause options, and uses one local model. No human participants were recruited, and no evidence of reduced workload, improved human accuracy or calibrated trust is claimed. A future controlled study could evaluate those outcomes.

**Privacy:** Never upload employer logs, account identifiers, credentials or internal documents. Analyst decisions in the demonstration remain in the current Streamlit session. No participant data are retained.

## Further reading

- Amershi et al., *Guidelines for Human-AI Interaction*, CHI 2019. https://doi.org/10.1145/3290605.3300233
