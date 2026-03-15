import json
import os
from openai import OpenAI

SYSTEM_PROMPT = """
You are the intent parser for Venom, a Linux CLI runtime.

Convert the user's request into strict JSON only.

Rules:
- Output valid JSON only.
- Do not output prose.
- Do not output markdown.
- Do not output shell commands.
- The "goal" field must be exactly one of:
  - disk_usage
  - find_large_files
  - top_processes
  - recent_files
  - summarize_directory
- Use short machine-readable values only.
- Do not invent goals outside the allowed list.
- If the request is unclear, choose the closest valid goal and place details in target or constraints.

Return JSON with exactly these fields:
{
  "goal": "...",
  "target": {},
  "constraints": {},
  "required_outputs": [],
  "risk_level": "low" | "medium" | "high"
}
"""

INTENT_SCHEMA = {
    "type": "object",
    "properties": {
        "goal": {
            "type": "string",
            "enum": [
                "disk_usage",
                "find_large_files",
                "top_processes",
                "recent_files",
                "summarize_directory"
            ]
        },
        "target": {"type": "object"},
        "constraints": {"type": "object"},
        "required_outputs": {
            "type": "array",
            "items": {"type": "string"}
        },
        "risk_level": {
            "type": "string",
            "enum": ["low", "medium", "high"]
        }
    },
    "required": ["goal", "target", "constraints", "required_outputs", "risk_level"],
    "additionalProperties": False
}


def parse_task_with_groq(task: str) -> dict:
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL", "moonshotai/kimi-k2-instruct")

    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set")

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": task,
            },
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "intent_spec",
                "schema": INTENT_SCHEMA,
            },
        },
    )

    content = response.choices[0].message.content
    return json.loads(content)