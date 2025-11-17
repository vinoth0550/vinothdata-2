
#  Classic Black - TEMPLATE 1

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import re
import os

app = FastAPI(title="Resume Builder API")

# ====== Templates ======
TEMPLATES = {
    "Classic Black": {
        "primary": colors.black,
        "secondary": colors.HexColor("#555555"),
        "text": colors.black,
        "sidebar_bg": colors.white,
        "sidebar_width": 0.3,
        "font_name": "Times-Roman",
        "font_name_bold": "Times-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 10, "paragraph": 3}
    }
}

# ====== Validation ======
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
def is_valid_email(email: str) -> bool:
    return re.match(EMAIL_REGEX, email) is not None

def is_valid_phone(phone: str) -> bool:
    return phone.isdigit() and len(phone) == 10

# ====== Resume Generation ======
def wrap_text_dynamic(c, text, font_name, font_size, max_width):
    c.setFont(font_name, font_size)
    lines = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        words = paragraph.split(" ")
        line = ""
        for word in words:
            if c.stringWidth((line + " " + word).strip(), font_name, font_size) <= max_width:
                line = (line + " " + word).strip()
            else:
                lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines

def draw_resume(c, style, data, photo_path=None):
    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]

    font_name = style["font_name"]
    font_name_bold = style["font_name_bold"]

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]

    section_gap = style["spacing"]["section"]
    paragraph_gap = style["spacing"]["paragraph"]

    main_start_y = height - margin - 30

    # Sidebar
    def draw_sidebar():
        c.setFillColor(style["sidebar_bg"])
        c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)

        sx = margin / 2
        sy = height - margin    

        # Add photo if available
        if photo_path and os.path.exists(photo_path):
            photo_size = 80
            c.drawImage(photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
            sy -= photo_size + section_gap

        for section in ["Email", "Phone", "Skills", "Languages", "Certifications"]:
            if data.get(section):
                c.setFont(font_name_bold, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sx, sy, section.upper())
                sy -= header_size + paragraph_gap

                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, sidebar_width - sx - 5)
                for line in lines:
                    c.drawString(sx, sy, line)
                    sy -= body_size + paragraph_gap
                sy -= section_gap

    # Main body
    def draw_main():
        y_position = main_start_y
        c.setFont(font_name_bold, title_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_width + margin, y_position, data["Full Name"].upper())
        y_position -= title_size + (section_gap * 2)

        for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
            if data.get(section):
                c.setFont(font_name_bold, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sidebar_width + margin, y_position, section.upper())

                y_position -= header_size + (paragraph_gap)

                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2 * margin)
                for line in lines:
                    c.drawString(sidebar_width + margin, y_position, line)
                    y_position -= body_size + paragraph_gap
                y_position -= section_gap * 1.5




    draw_sidebar()
    draw_main()



@app.post("/generate_resume")
async def generate_resume(
    full_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    profile_summary: str = Form(""),
    education: str = Form(""),
    skills: str = Form(""),
    work_experience: str = Form(""),
    languages: str = Form(""),
    certifications: str = Form(""),
    interests: str = Form(""),
    template: str = Form("Classic Black"),
    photo: UploadFile = File(None)
):
    # Validate
    if not is_valid_email(email):
        raise HTTPException(status_code=400, detail="Invalid email address")
    if not is_valid_phone(phone):
        raise HTTPException(status_code=400, detail="Invalid phone number")

    style = TEMPLATES.get(template, TEMPLATES["Classic Black"])

    # Save uploaded photo
    photo_path = None
    if photo:
        os.makedirs("uploads", exist_ok=True)
        photo_path = os.path.join("uploads", photo.filename)
        with open(photo_path, "wb") as f:
            f.write(await photo.read())

    # Generate PDF
    file_path = f"{full_name.replace(' ', '_')}_Resume.pdf"
    c = canvas.Canvas(file_path, pagesize=A4)

    data = {
        "Full Name": full_name,
        "Email": email,
        "Phone": phone,
        "Profile Summary": profile_summary,
        "Education": education,
        "Skills": skills,
        "Work Experience": work_experience,
        "Languages": languages,
        "Certifications": certifications,
        "Interests": interests
    }

    draw_resume(c, style, data, photo_path)
    c.save()

    return FileResponse(file_path, media_type="application/pdf", filename=os.path.basename(file_path))























