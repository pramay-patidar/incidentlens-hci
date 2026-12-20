
# IncidentLens

An AI-assisted incident diagnosis tool inspired by my 12 years of experience in banking technology and production support.

## Why I built this

During my banking experience, I often had to analyse multiple system logs to identify the cause of an incident. I wanted to explore whether AI could assist engineers with this process while allowing them to retain control over their decisions.

## How it works

The application provides three modes:

- Traditional: Users analyse system logs independently.
- AI-assisted: Users receive a suggested diagnosis from AI.
- Explainable AI: Users can also inspect the cited logs, explanations and uncertainty.

Users can accept a recommendation, override it or investigate further.

## Screenshots

### Traditional mode
![Traditional](screenshots/traditional.png)

### AI-assisted mode
![AI-assisted](screenshots/ai_assisted.png)

### Explainable AI mode
![Explainable AI](screenshots/explainable_ai.png)

## Testing and findings

The project contains 48 synthetic banking incident scenarios. I conducted 90 model evaluations, including a comparison of two prompt versions.

| Evaluation | V1 | V2 |
|---|---:|---:|
| Development accuracy | 73.3% | 76.7% |
| Final test accuracy | 58.3% | 58.3% |

Both versions correctly diagnosed all six final scenarios with sufficient evidence. However, both struggled when the available information was incomplete.

This helped me understand why AI recommendations need to be presented with appropriate uncertainty and why users should be able to question or override them.

## Technologies

Python, Streamlit, Ollama and Qwen2.5 3B Instruct.

## Run locally

Install and start Ollama, then run:

```bash
python -m pip install -r requirements.txt
ollama pull qwen2.5:3b-instruct
python -m streamlit run dashboard_final.py
```

## Documentation

- [Evaluation Report](docs/EVALUATION_REPORT.md)
- [HCI Design](docs/HCI_DESIGN.md)

## Limitations

This is an independent learning project using synthetic banking data. No real banking data or human participants were involved. The evaluation measures model performance, not improvements in human performance.
