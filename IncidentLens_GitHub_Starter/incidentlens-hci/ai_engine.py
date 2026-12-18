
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

Analyze the following incident using only the
provided logs.

{json.dumps(data, indent=2)}

Return a JSON object containing:
- cause: one of the possible causes
- evidence_ids: relevant log IDs
- explanation: justification for the diagnosis
- uncertainty: limitations of the available evidence

Do not invent evidence or assume missing information.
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

