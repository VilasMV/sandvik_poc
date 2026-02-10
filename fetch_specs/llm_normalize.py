import os
import json
from google import genai

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-2.5-flash"  # Free-tier safe


def normalize_with_llm(pruned_html: str, model_name: str) -> dict:
    prompt = f"""
You are a data extraction engine.

CRITICAL RULES:
- Extract specifications ONLY for the truck model named: {model_name}
- Ignore values for any other model or variant
- Use ONLY the information present in the HTML below
- Do NOT guess or infer values
- If a value is ambiguous or missing, return null
- Extract numeric values only (no units)
- Return STRICT JSON only
- No markdown, no explanations

HTML CONTENT (already cleaned):
{pruned_html}

OUTPUT JSON SCHEMA:
- Dimensions (LxWxH)
- payload_kg / GCW
- engine_power_kw
- operating_weight_kg
- top_speed_kmph
- box range (cubic metre)
- max torque
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
    )

    text = response.text.strip()

    # Safety: remove accidental markdown fences
    if text.startswith("```"):
        text = text.split("```")[1].strip()
    
    print("\nLLM Output:")
    print(text)

    return json.loads(text)
