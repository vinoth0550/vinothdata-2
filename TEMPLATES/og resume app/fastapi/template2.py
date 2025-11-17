
#  Modern Green - TEMPLATE 2

from fastapi import FastAPI, UploadFile, Form, HTTPException
from fastapi.responses import StreamingResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import re
import io
import tempfile

app = FastAPI(title="Resume Builder API")

# ===== Fonts Setup =====
FONTS_DIR = r"C:\Windows\Fonts"
FONT_MAP = {
    "Calibri": "calibri.ttf",
    "Calibri-Bold": "calibrib.ttf",
}
def register_all_fonts():
    for font_name, file_name in FONT_MAP.items():
        font_path = os.path.join(FONTS_DIR, file_name)
        if os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont(font_name, font_path))
            except Exception as e:
                print(f"Font registration failed: {e}")
register_all_fonts()

# ===== Templates =====
TEMPLATES = {
    "Modern Green": {
        "primary": colors.HexColor("#27AE60"),
        "secondary": colors.HexColor("#2ECC71"),
        "text": colors.HexColor("#333333"),
        "sidebar_bg": colors.HexColor("#ECF0F1"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 14, "paragraph": 5},
    }
}

# ===== Validation =====
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
def is_valid_email(email: str):
    return re.match(EMAIL_REGEX, email) is not None
def is_valid_phone(phone: str):
    return phone.isdigit() and len(phone) == 10

# ===== Core PDF Functions =====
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

def draw_resume(c, style, data, profile_photo_path=None):
    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]

    font_name = style["font_name"]
    font_name_bold = style["font_name_bold"]
    
    if font_name not in pdfmetrics.getRegisteredFontNames():
        font_name = "Helvetica"
    if font_name_bold not in pdfmetrics.getRegisteredFontNames():
        font_name_bold = "Helvetica-Bold"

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


        if profile_photo_path and os.path.exists(profile_photo_path):
            photo_size = 80
            c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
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

    # Main content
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
                y_position -= header_size + paragraph_gap
                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2 * margin)
                for line in lines:
                    c.drawString(sidebar_width + margin, y_position, line)
                    y_position -= body_size + paragraph_gap
                y_position -= section_gap * 1.5

    draw_sidebar()
    draw_main()

# ===== API Endpoint =====
@app.post("/generate_res")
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
    template: str = Form("Modern Green"),
    profile_photo: UploadFile | None = None
):
    # Validation
    if not is_valid_email(email):
        raise HTTPException(status_code=400, detail="Invalid email format")
    if not is_valid_phone(phone):
        raise HTTPException(status_code=400, detail="Invalid phone number")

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
        "Interests": interests,
    }

    style = TEMPLATES.get(template, TEMPLATES["Modern Green"])

    # Handle profile photo (save temporarily)
    profile_photo_path = None
    if profile_photo:
        with tempfile.NamedTemporaryFile(delete=False, suffix=os.path.splitext(profile_photo.filename)[1]) as tmp:
            profile_photo_path = tmp.name
            tmp.write(await profile_photo.read())


    # Generate PDF in memory
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    draw_resume(c, style, data, profile_photo_path)
    c.save()
    buffer.seek(0)

    # Clean up uploaded photo (optional, after PDF is created)
    if profile_photo_path and os.path.exists(profile_photo_path):
        os.remove(profile_photo_path)

    return StreamingResponse(
        buffer,
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename={full_name}_Resume.pdf"}
    )
