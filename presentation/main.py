from llm_slide_plan import generate_slide_plan
from ppt_renderer import render_ppt
from utils import load_json

MODEL_X = "TH551i"
MODEL_Y = "Competitor Model"

SPECS_X_PATH = "specs_x.json"
SPECS_Y_PATH = "specs_y.json"

TEMPLATE_PPT = "/home/vilasmv/Documents/sandvik/pipeline/presentation/Template.pptx"
OUTPUT_PPT = "/home/vilasmv/Documents/sandvik/pipeline/presentation/truck_comparison.pptx"


def main():
    specs_x = {"payload_kg": 45500, "engine_power_kw": 191, "max_torque": 1000, "Dimensions (LxWxH)": None, "operating_weight_kg": None, "top_speed_kmph": None, "box range (cubic metre)": None}
    specs_y = {
    "Dimensions (LxWxH)": "11500 x 3200 x 3200",
    "payload_kg": 51000,
    "engine_power_kw": None,
    "operating_weight_kg": 46870,
    "top_speed_kmph": None,
    "box range (cubic metre)": "24 - 30",
    "max torque": None
    }


    print("[INFO] Generating slide plan with Gemini...")
    slide_plan = generate_slide_plan(
        specs_x=specs_x,
        specs_y=specs_y,
        model_x=MODEL_X,
        model_y=MODEL_Y
    )

    print("[INFO] Rendering PPT using client template...")
    render_ppt(
        slide_plan=slide_plan,
        template_path=TEMPLATE_PPT,
        output_path=OUTPUT_PPT
    )

    print(f"[DONE] Presentation generated: {OUTPUT_PPT}")


if __name__ == "__main__":
    main()
