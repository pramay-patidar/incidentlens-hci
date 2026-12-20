# IncidentLens — Technical Evaluation Report

**Author:** Pramay Patidar  
**Evaluation period:** December 2026

## Objective

Assess whether a small local language model can select a supported diagnosis and cite available log entries, particularly when information is missing or conflicting. Compare a baseline prompt with a revised prompt emphasizing affirmative evidence, contradictory information, and abstention. Use the observed failure modes to motivate an HCI design. This is **not** a human-participant experiment.

## Method

- Model: `qwen2.5:3b-instruct`, called locally through Ollama.
- Shared inference settings: temperature 0, context window 4096, JSON schema with enumerated diagnoses and valid log IDs.
- V1: general diagnosis and evidence constraints.
- V2: more explicit requirements for affirmative evidence, separating symptoms from causes, considering conflicting log entries, and selecting Insufficient evidence when supported by the options.
- Inputs: incident ID, title, synthetic logs and candidate causes; no ground truth, reference evidence or scripted recommendations in prompts.
- 6 starter cases evaluated with V1, followed by 30 development cases evaluated with V1 and V2. V2 was designed after reviewing V1 development results.
- 12 fresh final cases evaluated using both frozen versions (24 calls). The final benchmark alternates which version runs first for each case.
- 90 recorded model evaluations total across these phases. They are not 90 independent incidents.
- Model runs were performed locally; developer functionality checks were performed separately. Exact software versions and hardware specifications were not systematically logged.

## Metrics

**Diagnosis accuracy:** predicted cause matches the synthetic reference label.

**Correct abstention:** the model selects Insufficient evidence on cases labeled as insufficient evidence. This is not calibrated confidence.

**Valid evidence IDs:** every cited ID exists in the case's logs. This is a structural check, not proof of correct attribution.

**Reference evidence coverage:** pooled intersection of unique cited IDs with the case's scenario reference IDs, divided by the pooled reference count. Coverage does not directly measure explanatory quality.

**Latency:** mean elapsed time per call, measured on the developer's local setup. It is not analyst task-completion time.

## Results

### Starter and development cases

| Dataset / group | V1 | V2 |
| --- | ---: | ---: |
| Starter accuracy (6) | 6/6 | Not run |
| Development overall (30) | 22/30 (73.3%) | 23/30 (76.7%) |
| Clear (10) | 10/10 | 10/10 |
| Distractor (12) | 12/12 | 12/12 |
| Insufficient evidence (8) | 0/8 | 1/8 |
| Development responses with valid IDs | 30/30 | 30/30 |
| Development reference coverage | 47/102 (46.1%) | 57/102 (55.9%) |
| Development mean latency | 7.74 s | 9.51 s |

The development comparison is exploratory because V2 was revised using this dataset. One extra correct case (+3.3 percentage points) is too little to establish a robust improvement.

### Fresh final validation cases

| Metric | V1 | V2 |
| --- | ---: | ---: |
| Overall diagnosis accuracy | 7/12 (58.3%) | 7/12 (58.3%) |
| Diagnosable cases | 6/6 (100%) | 6/6 (100%) |
| Insufficient-evidence cases | 1/6 (16.7%) | 1/6 (16.7%) |
| Successful model executions | 12/12 | 12/12 |
| Responses with valid evidence IDs | 12/12 | 12/12 |
| Cited IDs | 27 | 30 |
| Reference evidence coverage | 27/50 (54%) | 28/50 (56%) |
| Mean latency | 8.75 s | 10.03 s |

Both versions got the same seven cases correct. V2 cited slightly more reference evidence, while taking about 1.29 seconds longer on average; the sample is too small to generalize.

### Error analysis

On the six ambiguous final cases, both prompts correctly abstained only on FINAL-005 (file workflow produces no output), and misdiagnosed the other five.

| Scenario | Reference | V1 | V2 |
| --- | --- | --- | --- |
| FINAL-003 | Insufficient evidence | Comparison snapshot mismatch | Duplicate source records |
| FINAL-004 | Insufficient evidence | Job waiting for upstream input | Job waiting for upstream input |
| FINAL-006 | Insufficient evidence | Database lock contention | Database lock contention |
| FINAL-011 | Insufficient evidence | Write permission denied | Write permission denied |
| FINAL-012 | Insufficient evidence | Upstream service overloaded | Upstream service overloaded |

The model can return coherent diagnoses even when the reference scenario leaves competing causes unresolved. All citations may be structurally valid while the interpretation remains wrong. The prompt revision did not resolve this failure on the fresh set.

## Implications for interface design

- Display the suggestion as unverified, rather than as an established root cause.
- Let the analyst inspect raw, highlighted log entries.
- Present model-reported uncertainty without inventing numeric confidence.
- Explicitly allow analysts to override or defer a diagnosis and request more evidence.
- Keep source and prompt version visible; distinguish scripted examples from live predictions.

These are design responses to observed model errors, not evidence that the interface improves human decisions.

## Limitations and future work

Small synthetic benchmark, constrained-choice diagnosis, one model, no repeated trials per case, no independent annotation and no human usability study. Reference labels and examples were constructed with AI assistance and should be independently reviewed before stronger conclusions. A future counterbalanced study with support engineers could compare manual, AI-assisted and explainable conditions, measuring diagnosis accuracy, inappropriate acceptance of wrong recommendations, task time and perceived workload. No such study has yet occurred.

## Reproducibility

The original raw outputs are preserved under `results/`. Re-run the final paired benchmark using `python benchmark_final.py`. Earlier development CSVs are historical records, not a new run in this release.
