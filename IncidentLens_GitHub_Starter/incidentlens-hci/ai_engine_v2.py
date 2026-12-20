
import json
from ollama import Client

MODEL = "qwen2.5:3b-instruct"

client = Client(
    host="http://localhost:11434",
    timeout=120
)

def build_prompt(incident):
    data = {
        "incident_id": incident["id"],
        "title": incident["title"],
        "logs": incident["logs"],
        "possible_causes": incident["options"]
    }

    return f"""
You are a banking IT production support assistant.
Diagnose the incident using only the provided logs.

{json.dumps(data, indent=2)}

Decision rules:
- A specific cause requires affirmative log evidence that supports it
  and distinguishes it from the plausible alternatives.
- Missing or unavailable logs are not proof of system failure.
- Consider normal, contradictory, and historical log entries as well
  as errors. Distinguish a symptom from its immediate cause.
- If plausible causes cannot be distinguished using the logs, choose
  "Insufficient evidence" if it is one of the possible causes.
- If a specific cause is established, choose it even if its deeper
  underlying reason remains unknown. Do not abstain unnecessarily.
- When "Insufficient evidence" is unavailable, choose the best
  supported listed option and explicitly explain any remaining limits.

Return a JSON object containing:
- cause: exactly one of the possible causes
- evidence_ids: relevant IDs from the provided logs, including
  important contradictory evidence or recorded gaps when relevant
- explanation: briefly explain how the cited logs support the choice,
  distinguishing observations from inferences
- uncertainty: explain what remains unknown and, where warranted,
  specify a concrete diagnostic check or additional log needed

Never invent facts, log entries, or diagnostic results.
"""


def analyze_incident(incident):
    valid_ids = [log["id"] for log in incident["logs"]]

    schema = {
        "type": "object",
        "properties": {
            "cause": {
                "type": "string",
                "enum": incident["options"]
            },
            "evidence_ids": {
                "type": "array",
                "items": {
                    "type": "string",
                    "enum": valid_ids
                },
                "minItems": 1
            },
            "explanation": {"type": "string"},
            "uncertainty": {"type": "string"}
        },
        "required": [
            "cause",
            "evidence_ids",
            "explanation",
            "uncertainty"
        ]
    }

    response = client.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": build_prompt(incident)
            }
        ],
        format=schema,
        stream=False,
        options={
            "temperature": 0,
            "num_ctx": 4096
        }
    )

    result = json.loads(response.message.content)

    # Validate the diagnosis
    if result["cause"] not in incident["options"]:
        raise ValueError("Invalid root cause")

    # Validate cited evidence
    if not result["evidence_ids"] or not all(
        e in valid_ids for e in result["evidence_ids"]
    ):
        raise ValueError("Invalid evidence references")

    return result

