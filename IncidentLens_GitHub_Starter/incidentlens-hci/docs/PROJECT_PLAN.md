# Four-week project plan

## Scope
Create a small interactive Python prototype for simulated banking incident diagnosis
using evidence-linked model outputs, then evaluate the interface. This is an
independent learning project, not an original scientific discovery claim. Use
synthetic logs only. Keep the repo private until reviewed.

## Week 1 — Learn the baseline (4–6 hours)
1. Create GitHub account/profile; initialize private repository.
2. Run the demo and unit tests, understand the structured incident JSON.
3. Explain each case and correct answer in your own words.
4. Read Amershi et al. (2019) and Inkpen et al. (2023); write 1-page notes.
5. Add and validate at least six new fictional cases across categories.
Deliverable: runnable baseline and reviewed data.

## Week 2 — Build the AI-assisted interface (6–10 hours)
1. Learn Streamlit inputs, session state and simple layouts.
2. Create one interface with three condition modes. Keep the layout and logs identical.
3. Integrate one LLM provider or locally accessible model. Use fixed prompts and a
   small structured output schema: cause, evidence_ids, explanation, uncertainty note.
4. Reject nonexistent evidence IDs; verify cited lines support the claim manually.
5. Store fixed model outputs per case to show the same recommendation in B and C.
6. Document model name/version, prompt, settings, date and limitations.
Deliverable: usable prototype, model adapter and repeatable example runs.
Never commit API keys; use a local .env or provider's secure credential mechanism.
Do not send proprietary logs to an external model.

## Week 3 — Prepare the evaluation (5–8 hours)
1. Develop 12–18 matched synthetic study cases, distinct from development data.
2. Freeze the ground truth, case order rules and identical B/C model recommendations.
3. Prepare consent and pilot procedure; obtain appropriate approvals before recruitment.
4. Test the interface yourself for timing/scoring bugs (not scientific results).
5. If authorized, run a small voluntary pilot with consenting analysts.
Deliverable: documented protocol and actual data if authorized.

## Week 4 — Analyze and document (5–8 hours)
1. Compute descriptive accuracy, time, perceived workload and wrong-advice rejection.
2. Show individual paired differences and limits; no unsupported significance claim.
3. Write a concise technical research report and include screenshots, code and data provenance.
4. Review all public files for confidential information, secrets and identifiable data.
5. Publish verified completed code/documentation only if you approve; pin repository.
6. Update CV and SOP based only on completed work and actual results.
Deliverable: reproducible portfolio and clear limitations.

## MVP acceptance criteria
- All synthetic cases have valid evidence IDs and a reviewed answer key.
- Actual model outputs are clearly differentiated from scripted demo data.
- B and C show identical recommendation text, but only C shows evidence/explanation.
- Users can give independent final diagnoses and accept/reject AI recommendations.
- Data contains no real bank information or participant-identifiable data.
- A reader can reproduce the demo and understand what is and is not tested.
