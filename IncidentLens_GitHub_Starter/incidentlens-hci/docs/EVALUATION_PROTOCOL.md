# Proposed pilot evaluation (not yet performed)

## Question and design
Does showing log-linked explanations with an AI recommendation improve human
diagnostic accuracy and appropriate rejection of incorrect AI advice, as compared
with manual logs or the identical recommendation without explanation?

Use A (logs), B (logs + recommendation), C (logs + same recommendation + evidence).
B/C must have exactly the same underlying recommendation for each case. A case's
recommendation may be incorrect naturally or deliberately scripted for the controlled
experiment; distinguish actual model errors from intentionally seeded errors.

## Participants and ethics
Aim for a small exploratory voluntary pilot only if consent and appropriate approvals
are obtained. Participant expertise is self-described (e.g. junior/experienced).
No pressure from managers or employment implications. Use synthetic cases only;
do not collect names, employers or identifying details. Explain there may be
incorrect suggestions, participation is voluntary, and participants may withdraw.
Store raw records privately and securely; publish only aggregate results with
suitable privacy protections. If no approved participant study is possible, limit
the work to prototype verification and clearly state no user study was completed.

## Materials
Prepare 12–18 study cases, separate from development examples, with answer keys
reviewed by someone with domain expertise. Balance categories and difficulty, and
ensure B/C contain comparable proportions of correct and incorrect suggestions.

## Procedure
- Give each participant standardized instructions and an unrelated practice case.
- Assign each participant one of the six permutations ABC, ACB, BAC, BCA, CAB, CBA
  where practical to reduce order effects.
- Rotate matched case sets across conditions (so each participant sees distinct
  incidents; cases are not repeated across conditions for the same participant).
  Keep the total cases and time limits comparable.
- Start timing from case display (not clicking submit). Record final cause, duration,
  confidence, and B/C acceptance/rejection; use text and icons rather than color alone.
- Ask for perceived workload after each block. A simple self-report is acceptable for
  a pilot if clearly labeled; if using NASA-TLX, follow its actual subscales and protocol.
- Debrief participants about intentionally incorrect AI suggestions.

## Outcomes
Primary:
- Diagnosis accuracy = correct final diagnoses / valid cases.
- Wrong-advice rejection = rejected incorrect recommendations / shown incorrect
  recommendations in B/C (not applicable to A).
Secondary:
- Time to final diagnosis, in seconds.
- Correct-advice acceptance and confidence.
- Perceived workload (define scale in advance) and qualitative observations.

Use anonymous participant IDs, condition and case IDs. Record exclusions and missing
values. Report descriptive comparisons and paired participant differences with sample
size. An exploratory pilot cannot establish broad generalizability. Avoid treating
repeated cases as independent participants or claiming statistical significance
without a suitable pre-specified analysis.

## Data recording schema (no data yet)
participant_id, expertise_group, condition, case_id, recommendation_correct,
accepted_recommendation, final_cause_correct, time_seconds, confidence,
workload_rating, notes

Never commit participant-level raw records or other personal data to GitHub.
