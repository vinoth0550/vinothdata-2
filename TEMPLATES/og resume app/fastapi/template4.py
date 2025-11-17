

# Professional Blue -  TEMPLATE 4


from fastapi import FastAPI, UploadFile, Form
from fastapi.responses import FileResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import os, re, tempfile
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import language_tool_python

app = FastAPI(title="Resume Builder")

# Allow frontend access (adjust origin for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============= Font Setup =============
FONTS_DIR = r"C:\\Windows\\Fonts"
FONT_MAP = {
    "Calibri": "calibri.ttf",
    "Calibri-Bold": "calibrib.ttf"
}
for font_name, file_name in FONT_MAP.items():
    path = os.path.join(FONTS_DIR, file_name)
    if os.path.exists(path):
        pdfmetrics.registerFont(TTFont(font_name, path))

# ============= Templates =============
TEMPLATES = {
    "Professional Blue": {
        "primary": colors.HexColor("#2C3E50"),
        "secondary": colors.HexColor("#3498DB"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F5F5F5"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    }
}

EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

# ============= Grammar Tool =============
tool = language_tool_python.LanguageTool('en-US')

def correct_text(text: str) -> str:
    matches = tool.check(text)
    corrected = language_tool_python.utils.correct(text, matches)
    # Capitalize after punctuation
    corrected = re.sub(r'([.?,]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), corrected)
    return corrected

# ============= Utils =============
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

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]
    section_gap = style["spacing"]["section"]
    paragraph_gap = style["spacing"]["paragraph"]

    main_start_y = height - margin - 30

    # Sidebar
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

    # Main Content
    y = main_start_y
    c.setFont(font_name_bold, title_size)
    c.setFillColor(style["primary"])
    c.drawString(sidebar_width + margin, y, data["Full Name"].upper())
    y -= title_size + (section_gap * 2)

    for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
        if data.get(section):
            c.setFont(font_name_bold, header_size)
            c.setFillColor(style["primary"])
            c.drawString(sidebar_width + margin, y, section.upper())
            y -= header_size + paragraph_gap
            y -= body_size
            c.setFont(font_name, body_size)
            c.setFillColor(style["text"])
            lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2 * margin)
            for line in lines:
                c.drawString(sidebar_width + margin, y, line)
                y -= body_size + paragraph_gap
            y -= section_gap * 1.5

# ============= API Endpoints =============
@app.post("/generate_template-4")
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
    template: str = Form("Professional Blue"),
    photo: UploadFile | None = None
):
    if not re.match(EMAIL_REGEX, email):
        return JSONResponse(status_code=400, content={"error": "Invalid email"})
    if not (phone.isdigit() and len(phone) == 10):
        return JSONResponse(status_code=400, content={"error": "Invalid phone number"})

    style = TEMPLATES.get(template)
    if not style:
        return JSONResponse(status_code=400, content={"error": "Template not found"})

    #  Apply grammar correction automatically

    profile_summary = correct_text(profile_summary)
    education = correct_text(education)
    skills = correct_text(skills)
    work_experience = correct_text(work_experience)
    languages = correct_text(languages)
    certifications = correct_text(certifications)
    interests = correct_text(interests)

    tmp_dir = tempfile.mkdtemp()
    pdf_path = os.path.join(tmp_dir, f"{full_name}_Resume.pdf")

    photo_path = None
    if photo:
        photo_path = os.path.join(tmp_dir, photo.filename)
        with open(photo_path, "wb") as f:
            f.write(await photo.read())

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

    c = canvas.Canvas(pdf_path, pagesize=A4)
    draw_resume(c, style, data, profile_photo_path=photo_path)
    c.save()

    return FileResponse(pdf_path, filename=f"{full_name}_Resume.pdf", media_type="application/pdf")
