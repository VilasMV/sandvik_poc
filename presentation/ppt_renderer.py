from pptx import Presentation
from pptx.util import Inches, Pt
from copy import deepcopy


def duplicate_slide(prs, slide):
    blank = prs.slide_layouts[6]
    new_slide = prs.slides.add_slide(blank)

    for shape in slide.shapes:
        new_slide.shapes._spTree.insert_element_before(
            deepcopy(shape._element),
            'p:extLst'
        )
    return new_slide


def add_title(slide, text):
    box = slide.shapes.add_textbox(
        Inches(0.8), Inches(0.5), Inches(8.5), Inches(1.2)
    )
    tf = box.text_frame
    tf.text = text
    tf.paragraphs[0].font.size = Pt(36)
    tf.paragraphs[0].font.bold = True


def add_two_column_comparison(slide, title, left, right):
    add_title(slide, title)

    # LEFT
    left_box = slide.shapes.add_textbox(
        Inches(0.6), Inches(2), Inches(4.2), Inches(4)
    )
    tf = left_box.text_frame
    p = tf.paragraphs[0]
    p.text = left["name"]
    p.font.bold = True
    p.font.size = Pt(20)

    for b in left["bullets"][:4]:
        pb = tf.add_paragraph()
        pb.text = b
        pb.level = 1
        pb.font.size = Pt(16)

    # RIGHT
    right_box = slide.shapes.add_textbox(
        Inches(5), Inches(2), Inches(4.2), Inches(4)
    )
    tf = right_box.text_frame
    p = tf.paragraphs[0]
    p.text = right["name"]
    p.font.bold = True
    p.font.size = Pt(20)

    for b in right["bullets"][:4]:
        pb = tf.add_paragraph()
        pb.text = b
        pb.level = 1
        pb.font.size = Pt(16)


def add_bullet_slide(slide, title, bullets):
    add_title(slide, title)

    box = slide.shapes.add_textbox(
        Inches(1.2), Inches(2), Inches(7.5), Inches(4)
    )
    tf = box.text_frame

    for b in bullets[:3]:
        p = tf.add_paragraph()
        p.text = b
        p.level = 1
        p.font.size = Pt(18)


def render_ppt(slide_plan, template_path, output_path):
    prs = Presentation(template_path)
    base = prs.slides[0]

    # clear extra slides
    while len(prs.slides) > 1:
        rId = prs.slides._sldIdLst[-1].rId
        prs.part.drop_rel(rId)
        del prs.slides._sldIdLst[-1]

    # First slide
    slide = base
    s0 = slide_plan["slides"][0]
    add_title(slide, s0["title"])

    # Rest
    for s in slide_plan["slides"][1:]:
        slide = duplicate_slide(prs, base)

        if s["type"] == "comparison":
            add_two_column_comparison(
                slide,
                s["title"],
                s["left_model"],
                s["right_model"]
            )

        elif s["type"] == "advantages":
            add_bullet_slide(slide, s["title"], s["bullets"])

    prs.save(output_path)
