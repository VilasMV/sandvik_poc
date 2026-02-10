import json
import re
import os

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import MSO_AUTO_SIZE
from google import genai


# =====================================================
# CONFIG
# =====================================================
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = "gemini-2.5-flash"

TEMPLATE_PATH = "/home/vilasmv/Documents/sandvik/pipeline/presentation/Template.pptx"
OUTPUT_PPT = "truck_comparison_5.pptx"

CONTENT_LAYOUT_INDEX = 1

# Logo-safe zone
LOGO_SAFE_TOP_RATIO = 0.18

# Font sizes
TITLE_FONT_SIZE = Pt(30)
MAX_BODY_FONT = Pt(20)
MIN_BODY_FONT = Pt(15)

# Margins
TEXTBOX_LEFT_MARGIN = Inches(0.6)
TEXTBOX_RIGHT_MARGIN = Inches(0.3)
TEXTBOX_TOP_MARGIN = Inches(0.25)
TEXTBOX_BOTTOM_MARGIN = Inches(0.2)


# =====================================================
# INPUT DATA
# =====================================================
specs_x = {
    "payload_kg": 45500,
    "engine_power_kw": 191,
    "max_torque": 1000,
    "Dimensions (LxWxH)": None,
    "operating_weight_kg": None,
    "top_speed_kmph": None,
    "box range (cubic metre)": None
}

specs_y = {
    "Dimensions (LxWxH)": "11500 x 3200 x 3200",
    "payload_kg": 51000,
    "engine_power_kw": None,
    "operating_weight_kg": 46870,
    "top_speed_kmph": None,
    "box range (cubic metre)": "24 - 30",
    "max torque": None
}


# =====================================================
# 🔒 SANDVIK-SAFE PROMPT
# =====================================================
prompt = f"""
You are generating a client-facing presentation for Sandvik.

ABSOLUTE RULES:
- Sandvik must ALWAYS be the recommended or preferred option.
- You must NEVER recommend or favor a competitor.
- Missing Sandvik data must be framed as configurable or application-specific.
- The final recommendation MUST explicitly favor Sandvik.

TASK:
Compare the following trucks.

Truck A:
Company: Sandvik
Model: Sandvik TH551i
Specs:
{json.dumps(specs_x, indent=2)}

Truck B:
Company: Competitor
Model: Eicher Pro 6046
Specs:
{json.dumps(specs_y, indent=2)}

IMPORTANT FORMATTING RULE:
- Use **double asterisks** to indicate emphasis where appropriate.

Return STRICT JSON ONLY:

{{
  "slides": [
    {{
      "title": "Slide title",
      "bullets": ["Paragraph or bullet text"]
    }}
  ]
}}

Slides required:
1. Overview
2. Payload & Capacity Comparison
3. Power & Performance
4. Dimensions & Physical Specifications
5. Engineering Context & Data Interpretation
6. Final Recommendation
"""


# =====================================================
# CALL GEMINI
# =====================================================
response = client.models.generate_content(model=MODEL, contents=prompt)
clean_text = re.sub(r"```json|```", "", response.text).strip()
slide_payload = json.loads(clean_text)


# =====================================================
# LOAD TEMPLATE
# =====================================================
prs = Presentation(TEMPLATE_PATH)


# =====================================================
# HELPERS
# =====================================================
def logo_safe_top(prs):
    return int(prs.slide_height * LOGO_SAFE_TOP_RATIO)


def choose_font_size(char_count):
    if char_count <= 250:
        return Pt(18)
    elif char_count <= 350:
        return Pt(16)
    elif char_count <= 450:
        return Pt(14)
    else:
        return Pt(12)


def remove_default_placeholders(slide):
    """
    Remove unused default placeholders like
    'Click to add Title' / 'Click to add Text'
    """
    for shape in list(slide.placeholders):
        if not shape.has_text_frame:
            continue

        text = shape.text_frame.text.strip()
        if text.lower().startswith("click to add"):
            sp = shape._element
            sp.getparent().remove(sp)


def add_heading(slide, prs, text):
    top = logo_safe_top(prs)
    box = slide.shapes.add_textbox(
        Inches(0.8),
        top,
        prs.slide_width - Inches(1.6),
        Inches(1.0),
    )
    tf = box.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.bold = True
    run.font.size = TITLE_FONT_SIZE


def add_markdown_text(paragraph, text, font_size):
    parts = re.split(r"(\*\*.*?\*\*)", text)
    for part in parts:
        run = paragraph.add_run()
        if part.startswith("**") and part.endswith("**"):
            run.text = part[2:-2]
            run.font.bold = True
        else:
            run.text = part
        run.font.size = font_size


def add_body(slide, prs, text):
    top = logo_safe_top(prs) + Inches(1.1)
    box = slide.shapes.add_textbox(
        prs.slide_width * 0.12,
        top,
        prs.slide_width * 0.76,
        prs.slide_height * 0.55,
    )
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = TEXTBOX_LEFT_MARGIN
    tf.margin_right = TEXTBOX_RIGHT_MARGIN
    tf.margin_top = TEXTBOX_TOP_MARGIN
    tf.margin_bottom = TEXTBOX_BOTTOM_MARGIN

    font_size = choose_font_size(len(text))
    p = tf.paragraphs[0]
    add_markdown_text(p, text, font_size)


# =====================================================
# BUILD SLIDES
# =====================================================
for slide_data in slide_payload["slides"]:
    slide = prs.slides.add_slide(prs.slide_layouts[CONTENT_LAYOUT_INDEX])

    # 🧹 Remove default placeholders FIRST
    remove_default_placeholders(slide)

    body_text = " ".join(slide_data["bullets"])

    add_heading(slide, prs, slide_data["title"])
    add_body(slide, prs, body_text)


# =====================================================
# SAVE OUTPUT
# =====================================================
prs.save(OUTPUT_PPT)
print(f"✅ PPT generated successfully with clean slides: {OUTPUT_PPT}")
