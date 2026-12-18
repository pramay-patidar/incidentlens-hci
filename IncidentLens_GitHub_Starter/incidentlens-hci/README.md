# IncidentLens — Human-AI Incident Triage

**Status: initial offline prototype, in development.** No LLM has been integrated,
no human-participant study has been conducted, and no performance results are claimed.

## Motivation

Production support engineers in complex financial systems often need to interpret
multiple alerts under time pressure. IncidentLens explores how an AI interface can
make its recommendations verifiable rather than asking analysts to trust them blindly.

## Research question

Do evidence-backed AI explanations help analysts diagnose synthetic banking IT
incidents more accurately while recognizing incorrect AI recommendations, and do
the effects differ with user expertise?

## Planned conditions

| A — Manual | B — Recommendation | C — Evidence-backed |
| --- | --- | --- |
| Logs only | Same logs + model recommendation | Same logs + same recommendation + evidence |
| Human diagnosis | Human verifies | Human verifies and inspects cited log lines |

## Run the starter

Requires Python 3.10+. No third-party dependencies, credentials or client data.
This is a terminal interface for learning and debugging, not the final HCI interface.
Suggestions in the demo are scripted examples, including intentionally incorrect
ones, explicitly marked as simulated.

```bash
python app.py
python -m unittest discover -s tests -v
```

## Roadmap

- [x] Define initial project and evaluation plan.
- [x] Provide six wholly synthetic incident cases and an offline demo scaffold.
- [ ] Review synthetic case ground truth and add matched cases.
- [ ] Build a small Streamlit interface with human decision controls.
- [ ] Integrate one real LLM using a structured output contract and validate evidence IDs.
- [ ] Freeze model outputs and design a counterbalanced pilot protocol.
- [ ] Obtain appropriate participant consent/approval; run an authorized pilot.
- [ ] Document actual results, limitations and future work.

See [project plan](docs/PROJECT_PLAN.md), [evaluation protocol](docs/EVALUATION_PROTOCOL.md)
and [data provenance](data/README.md).

**Privacy:** Synthetic simulation only. Do not connect to production systems or
commit real banking logs, internal documents, secrets or participant-identifiable data.
Do not treat diagnostic suggestions as production instructions.

## References for further reading

- Amershi et al., Guidelines for Human-AI Interaction (CHI 2019):
  https://www.microsoft.com/en-us/research/publication/guidelines-for-human-ai-interaction/
- Inkpen et al., Advancing Human-AI Complementarity (TOCHI 2023):
  https://arxiv.org/abs/2208.07960
- NASA Task Load Index: https://www.nasa.gov/human-systems-integration-division/nasa-task-load-index-tlx/
