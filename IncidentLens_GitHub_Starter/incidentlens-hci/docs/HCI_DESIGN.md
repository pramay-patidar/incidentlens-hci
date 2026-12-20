# HCI Design Notes

## Intended user and context

A production support engineer investigates a synthetic banking incident by reading system logs and selecting a likely cause. The motivating experience comes from banking operations and automation work, where engineers frequently consolidate information, interpret failures and communicate the next action. This application is not connected to any bank.

## Design question

How can an incident investigation interface help an analyst inspect AI recommendations, recognize uncertainty and retain control of the diagnosis when evidence is incomplete?

## Design decisions

| Design choice | Motivation |
| --- | --- |
| Three modes, with the same logs | Expose differences in available assistance while keeping the incident context visible. |
| Same cached AI recommendation in B and C | Avoid a fresh generation confounding the demonstration of additional explanation. |
| Highlighted cited entries, with explicit log severity labels | Make citation tracing easier while distinguishing AI-selected evidence from error severity. |
| Unverified-suggestion warning and model-reported uncertainty | Avoid implying that fluent text or valid citations establish correctness. |
| Accept, override, investigate further | Preserve analyst agency; avoid forcing a definitive diagnosis when more evidence is needed. |
| Explicit review confirmation and optional decision reason | Prompt deliberate verification. A checkbox cannot prove actual review. |
| Additional checks recorded when deferring | Make investigation an actionable alternative to guessing. |
| Answer key after submission | Provide developer practice feedback without showing the reference answer beforehand. |

The designer checked the three interface modes, live model output and override workflow locally. These are functionality checks, not participant data or proof of usability. Switching modes on the same known case is not an independent trial.

## Future evaluation

A controlled HCI study could test whether evidence highlighting and uncertainty disclosure improve recognition of incorrect AI advice. Use matched cases, counterbalanced assignments, frozen recommendations, appropriately recruited participants and informed consent/approval. Possible outcomes include human diagnosis accuracy, appropriate acceptance and override, task duration, workload and qualitative feedback. The current prototype does not estimate any of those effects.
