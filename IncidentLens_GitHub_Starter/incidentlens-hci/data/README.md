# Synthetic incident data

- `incidents.json` — 6 starter/practice scenarios.
- `test_incidents.json` — 30 development cases (10 clear, 12 distractor, 8 ambiguous).
- `final_incidents.json` — 12 separate final-validation cases (6 diagnosable, 6 ambiguous).

Each case contains a unique identifier, title, candidate causes, log entries with unique local IDs, a reference diagnosis and a scripted recommendation. Development and final cases include difficulty, category and reference evidence IDs. Reference labels are synthetic, AI-assisted constructions, not operationally verified outcomes or independently annotated research data.

The live prompt is built only from the ID, title, logs and possible causes. The reference labels and scripted recommendations are not passed into the model. Scripted practice is intentionally separate from live inference and available on the starter scenarios.

All examples are synthetic; do not substitute real banking logs or data.
