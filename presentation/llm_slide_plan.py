import os
import json
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-2.5-flash"


SLIDE_SCHEMA = {
    "slides": [
        {
            "type": "title",
            "title": "",
            "subtitle": ""
        },
        {
            "type": "comparison",
            "title": "",
            "left_model": {
                "name": "",
                "bullets": []
            },
            "right_model": {
                "name": "",
                "bullets": []
            }
        },
        {
            "type": "advantages",
            "title": "",
            "bullets": []
        }
    ]
}


def generate_slide_plan(specs_x: dict, specs_y: dict,
                        model_x: str, model_y: str) -> dict:
    prompt = f"""
You are a presentation planning engine.

Generate a slide plan as STRICT JSON.

Rules:
- Use ONLY the provided data
- Do NOT invent numbers
- Highlight advantages of {model_x}
- Keep bullets short and factual
- Return STRICT JSON only
- No markdown, no explanations

Company X ({model_x}) specs:
{json.dumps(specs_x, indent=2)}

Company Y ({model_y}) specs:
{json.dumps(specs_y, indent=2)}

Output JSON MUST follow this schema exactly:
{json.dumps(SLIDE_SCHEMA, indent=2)}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("```")[1].strip()

    return json.loads(text)
