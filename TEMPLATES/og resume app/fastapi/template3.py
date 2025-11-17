
# #  Creative Teal - TEMPLATE 3


# import os, re, shutil, tempfile, uuid
# from typing import Optional
# from fastapi import FastAPI, Form, File, UploadFile, HTTPException
# from fastapi.responses import FileResponse
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# import language_tool_python

# app = FastAPI(title="Resume Builder API")

# # ===== Fonts Setup =====
# FONTS_DIR = r"C:\Windows\Fonts"
# FONT_MAP = {"Arial": "arial.ttf", "Arial-Bold": "arialbd.ttf"}
# def register_all_fonts():
#     for font_name, file_name in FONT_MAP.items():
#         font_path = os.path.join(FONTS_DIR, file_name)
#         if os.path.exists(font_path):
#             try:
#                 pdfmetrics.registerFont(TTFont(font_name, font_path))
#             except: pass
# register_all_fonts()

# # ===== Templates =====
# TEMPLATES = {
#     "Creative Teal": {
#         "primary": colors.HexColor("#12A89D"),
#         "secondary": colors.HexColor("#16C2B3"),
#         "text": colors.HexColor("#222222"),
#         "sidebar_bg": colors.HexColor("#F8F9FA"),
#         "sidebar_width": 0.22,
#         "font_name": "Arial",
#         "font_name_bold": "Arial-Bold",
#         "font_sizes": {"title": 20, "header": 13, "body": 11},
#         "spacing": {"section": 16, "paragraph": 6}
#     }
# }

# # ===== Validation =====
# EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
# def is_valid_email(email): return re.match(EMAIL_REGEX, email) is not None
# def is_valid_phone(phone): return phone.isdigit() and len(phone) == 10

# # ===== Grammar Correction =====
# tool = language_tool_python.LanguageTool('en-US')

# def wrap_text(c, text, font_name, font_size, max_width):
#     c.setFont(font_name, font_size)
#     lines, line = [], ""
#     for word in text.split():
#         if c.stringWidth((line + " " + word).strip(), font_name, font_size) <= max_width:
#             line = (line + " " + word).strip()
#         else:
#             lines.append(line)
#             line = word
#     if line: lines.append(line)
#     return lines

# def draw_resume(c, style, data, photo_path: Optional[str] = None):
#     width, height = A4
#     margin = 40
#     sidebar_width = width * style["sidebar_width"]

#     font_name = style["font_name"]
#     font_name_bold = style["font_name_bold"]
#     if font_name not in pdfmetrics.getRegisteredFontNames():
#         font_name, font_name_bold = "Helvetica", "Helvetica-Bold"

#     title_size = style["font_sizes"]["title"]
#     header_size = style["font_sizes"]["header"]
#     body_size = style["font_sizes"]["body"]
#     section_gap = style["spacing"]["section"]
#     paragraph_gap = style["spacing"]["paragraph"]

#     main_start_y = height - margin - 30

#     # Sidebar
#     c.setFillColor(style["sidebar_bg"])
#     c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
#     sx, sy = margin/2, main_start_y

#     if photo_path and os.path.exists(photo_path):
#         photo_size = 80
#         c.drawImage(photo_path, sx, sy-photo_size, width=photo_size, height=photo_size, mask="auto")
#         sy -= photo_size + section_gap

#     for section in ["Email", "Phone", "Skills", "Languages", "Certifications"]:
#         if data.get(section):
#             c.setFont(font_name_bold, header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sx, sy, section.upper())
#             sy -= header_size + paragraph_gap
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
#             for line in wrap_text(c, data[section], font_name, body_size, sidebar_width-sx-5):
#                 c.drawString(sx, sy, line)
#                 sy -= body_size + paragraph_gap
#             sy -= section_gap

#     # Main
#     y = main_start_y
#     c.setFont(font_name_bold, title_size)
#     c.setFillColor(style["primary"])
#     c.drawString(sidebar_width+margin, y, data["Full Name"].upper())
#     y -= title_size + (section_gap*2)

#     for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
#         if data.get(section):
#             c.setFont(font_name_bold, header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sidebar_width+margin, y, section.upper())
#             y -= header_size + paragraph_gap + body_size
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
#             for line in wrap_text(c, data[section], font_name, body_size, width-sidebar_width-2*margin):
#                 c.drawString(sidebar_width+margin, y, line)
#                 y -= body_size + paragraph_gap
#             y -= section_gap*1.5

# @app.post("/resume/")
# async def generate_resume(
#     full_name: str = Form(...),
#     email: str = Form(...),
#     phone: str = Form(...),
#     profile_summary: str = Form(""),
#     education: str = Form(""),
#     skills: str = Form(""),
#     work_experience: str = Form(""),
#     languages: str = Form(""),
#     certifications: str = Form(""),
#     interests: str = Form(""),
#     template: str = Form("Creative Teal"),
#     photo: Optional[UploadFile] = File(None)
# ):
#     """Single endpoint: upload photo + resume details → PDF"""
#     if not is_valid_email(email):
#         raise HTTPException(400, "Invalid email")
#     if not is_valid_phone(phone):
#         raise HTTPException(400, "Phone must be 10 digits")
#     if template not in TEMPLATES:
#         raise HTTPException(400, "Template not found")

#     # save photo if uploaded
#     # photo_path = None
#     # if photo:
#     #     temp_dir = tempfile.mkdtemp()
#     #     photo_path = os.path.join(temp_dir, f"{uuid.uuid4()}_{file.filename}")
#     #     with open(photo_path, "wb") as buffer:
#     #         shutil.copyfileobj(photo.file, buffer)


#     # save photo if uploaded
# photo_path = None
# if photo:
#     temp_dir = tempfile.mkdtemp()
#     photo_path = os.path.join(temp_dir, f"{uuid.uuid4()}_{photo.filename}")  # FIXED
#     with open(photo_path, "wb") as buffer:
#         shutil.copyfileobj(photo.file, buffer)


#     # grammar correction (example: profile_summary only)
#     matches = tool.check(profile_summary)
#     profile_summary = language_tool_python.utils.correct(profile_summary, matches)

#     data = {
#         "Full Name": full_name,
#         "Email": email,
#         "Phone": phone,
#         "Profile Summary": profile_summary,
#         "Education": education,
#         "Skills": skills,
#         "Work Experience": work_experience,
#         "Languages": languages,
#         "Certifications": certifications,
#         "Interests": interests,
#     }

#     out_file = os.path.join(tempfile.gettempdir(), f"{uuid.uuid4()}_resume.pdf")
#     c = canvas.Canvas(out_file, pagesize=A4)
#     draw_resume(c, TEMPLATES[template], data, photo_path)
#     c.save()

#     return FileResponse(out_file, filename=f"{full_name}_Resume.pdf")



















#  Creative Teal - TEMPLATE 3

# import os, re, shutil, tempfile, uuid
# from typing import Optional
# from fastapi import FastAPI, Form, File, UploadFile, HTTPException
# from fastapi.responses import FileResponse
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# import language_tool_python

# app = FastAPI(title="Resume Builder API")

# # ===== Fonts Setup =====
# FONTS_DIR = r"C:\Windows\Fonts"
# FONT_MAP = {"Arial": "arial.ttf", "Arial-Bold": "arialbd.ttf"}
# def register_all_fonts():
#     for font_name, file_name in FONT_MAP.items():
#         font_path = os.path.join(FONTS_DIR, file_name)
#         if os.path.exists(font_path):
#             try:
#                 pdfmetrics.registerFont(TTFont(font_name, font_path))
#             except:
#                 pass
# register_all_fonts()

# # ===== Templates =====
# TEMPLATES = {
#     "Creative Teal": {
#         "primary": colors.HexColor("#12A89D"),
#         "secondary": colors.HexColor("#16C2B3"),
#         "text": colors.HexColor("#222222"),
#         "sidebar_bg": colors.HexColor("#F8F9FA"),
#         "sidebar_width": 0.22,
#         "font_name": "Arial",
#         "font_name_bold": "Arial-Bold",
#         "font_sizes": {"title": 20, "header": 13, "body": 11},
#         "spacing": {"section": 16, "paragraph": 6}
#     }
# }

# # ===== Validation =====
# EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
# def is_valid_email(email): return re.match(EMAIL_REGEX, email) is not None
# def is_valid_phone(phone): return phone.isdigit() and len(phone) == 10

# # ===== Grammar Correction =====
# tool = language_tool_python.LanguageTool('en-US')

# def wrap_text(c, text, font_name, font_size, max_width):
#     c.setFont(font_name, font_size)
#     lines, line = [], ""
#     for word in text.split():
#         if c.stringWidth((line + " " + word).strip(), font_name, font_size) <= max_width:
#             line = (line + " " + word).strip()
#         else:
#             lines.append(line)
#             line = word
#     if line: lines.append(line)
#     return lines

# def draw_resume(c, style, data, photo_path: Optional[str] = None):
#     width, height = A4
#     margin = 40
#     sidebar_width = width * style["sidebar_width"]

#     font_name = style["font_name"]
#     font_name_bold = style["font_name_bold"]
#     if font_name not in pdfmetrics.getRegisteredFontNames():
#         font_name, font_name_bold = "Helvetica", "Helvetica-Bold"

#     title_size = style["font_sizes"]["title"]
#     header_size = style["font_sizes"]["header"]
#     body_size = style["font_sizes"]["body"]
#     section_gap = style["spacing"]["section"]
#     paragraph_gap = style["spacing"]["paragraph"]

#     main_start_y = height - margin - 30

#     # Sidebar
#     c.setFillColor(style["sidebar_bg"])
#     c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
#     sx, sy = margin/2, main_start_y

#     if photo_path and os.path.exists(photo_path):
#         photo_size = 80
#         c.drawImage(photo_path, sx, sy-photo_size, width=photo_size, height=photo_size, mask="auto")
#         sy -= photo_size + section_gap

#     for section in ["Email", "Phone", "Skills", "Languages", "Certifications"]:
#         if data.get(section):
#             c.setFont(font_name_bold, header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sx, sy, section.upper())
#             sy -= header_size + paragraph_gap
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
#             for line in wrap_text(c, data[section], font_name, body_size, sidebar_width-sx-5):
#                 c.drawString(sx, sy, line)
#                 sy -= body_size + paragraph_gap
#             sy -= section_gap

#     # Main
#     y = main_start_y
#     c.setFont(font_name_bold, title_size)
#     c.setFillColor(style["primary"])
#     c.drawString(sidebar_width+margin, y, data["Full Name"].upper())
#     y -= title_size + (section_gap*2)

#     for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
#         if data.get(section):
#             c.setFont(font_name_bold, header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sidebar_width+margin, y, section.upper())
#             y -= header_size + paragraph_gap + body_size
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
#             for line in wrap_text(c, data[section], font_name, body_size, width-sidebar_width-2*margin):
#                 c.drawString(sidebar_width+margin, y, line)
#                 y -= body_size + paragraph_gap
#             y -= section_gap*1.5

# @app.post("/resume/")
# async def generate_resume(
#     full_name: str = Form(...),
#     email: str = Form(...),
#     phone: str = Form(...),
#     profile_summary: str = Form(""),
#     education: str = Form(""),
#     skills: str = Form(""),
#     work_experience: str = Form(""),
#     languages: str = Form(""),
#     certifications: str = Form(""),
#     interests: str = Form(""),
#     template: str = Form("Creative Teal"),
#     photo: Optional[UploadFile] = File(None)
# ):
#     """Single endpoint: upload photo + resume details → PDF"""

#     # validations
#     if not is_valid_email(email):
#         raise HTTPException(400, "Invalid email")
#     if not is_valid_phone(phone):
#         raise HTTPException(400, "Phone must be 10 digits")
#     if template not in TEMPLATES:
#         raise HTTPException(400, "Template not found")

#     # save photo if uploaded
#     photo_path = None
#     if photo:
#         temp_dir = tempfile.mkdtemp()
#         photo_path = os.path.join(temp_dir, f"{uuid.uuid4()}_{photo.filename}")
#         with open(photo_path, "wb") as buffer:
#             shutil.copyfileobj(photo.file, buffer)

#     # grammar correction (profile_summary only for now)
#     matches = tool.check(profile_summary)
#     profile_summary = language_tool_python.utils.correct(profile_summary, matches)

#     data = {
#         "Full Name": full_name,
#         "Email": email,
#         "Phone": phone,
#         "Profile Summary": profile_summary,
#         "Education": education,
#         "Skills": skills,
#         "Work Experience": work_experience,
#         "Languages": languages,
#         "Certifications": certifications,
#         "Interests": interests,
#     }

#     out_file = os.path.join(tempfile.gettempdir(), f"{uuid.uuid4()}_resume.pdf")
#     c = canvas.Canvas(out_file, pagesize=A4)
#     draw_resume(c, TEMPLATES[template], data, photo_path)
#     c.save()

#     return FileResponse(out_file, filename=f"{full_name}_Resume.pdf")





#  Creative Teal - TEMPLATE 3




import os, re, shutil, tempfile, uuid
from typing import Optional
from fastapi import FastAPI, Form, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import language_tool_python

app = FastAPI(title="Resume Builder API")

# ===== Fonts Setup =====
FONTS_DIR = r"C:\Windows\Fonts"
FONT_MAP = {
    "Arial": "arial.ttf",
    "Arial-Bold": "arialbd.ttf"
}

def register_all_fonts():
    for font_name, file_name in FONT_MAP.items():
        font_path = os.path.join(FONTS_DIR, file_name)
        if os.path.exists(font_path):
            try:
                pdfmetrics.registerFont(TTFont(font_name, font_path))
            except:
                pass

register_all_fonts()

# ===== Templates =====
TEMPLATES = {
    "Creative Teal": {
        "primary": colors.HexColor("#12A89D"),
        "secondary": colors.HexColor("#16C2B3"),
        "text": colors.HexColor("#222222"),
        "sidebar_bg": colors.HexColor("#F8F9FA"),
        "sidebar_width": 0.22,
        "font_name": "Arial",
        "font_name_bold": "Arial-Bold",
        "font_sizes": {"title": 20, "header": 13, "body": 11},
        "spacing": {"section": 16, "paragraph": 6}
    }
}

# ===== Validation =====
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'

def is_valid_email(email):
    return re.match(EMAIL_REGEX, email) is not None

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

# ===== Grammar Correction =====
tool = language_tool_python.LanguageTool('en-US')

 
def wrap_text(c, text, font_name, font_size, max_width):
    c.setFont(font_name, font_size)
    lines, line = [], ""
    for word in text.split():
        if c.stringWidth((line + " " + word).strip(), font_name, font_size) <= max_width:
            line = (line + " " + word).strip()
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def draw_resume(c, style, data, photo_path: Optional[str] = None):
    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]

    font_name = style["font_name"]
    font_name_bold = style["font_name_bold"]

    if font_name not in pdfmetrics.getRegisteredFontNames():
        font_name, font_name_bold = "Helvetica", "Helvetica-Bold"

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]
    section_gap = style["spacing"]["section"]
    paragraph_gap = style["spacing"]["paragraph"]

    main_start_y = height - margin - 30

    # Sidebar
    c.setFillColor(style["sidebar_bg"])
    c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
    

    #

    sx = margin / 2
    sy = height - margin    

    #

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
            for line in wrap_text(c, data[section], font_name, body_size, sidebar_width - sx - 5):
                c.drawString(sx, sy, line)
                sy -= body_size + paragraph_gap
            sy -= section_gap

    # Main Section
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
            y -= header_size + paragraph_gap + body_size
            c.setFont(font_name, body_size)
            c.setFillColor(style["text"])
            for line in wrap_text(c, data[section], font_name, body_size, width - sidebar_width - 2*margin):
                c.drawString(sidebar_width + margin, y, line)
                y -= body_size + paragraph_gap
            y -= section_gap * 1.5

@app.post("/resume/")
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
    template: str = Form("Creative Teal"),
    photo: UploadFile = File(None)
):
    """Single endpoint: upload photo + resume details → PDF"""

    # validations
    if not is_valid_email(email):
        raise HTTPException(400, "Invalid email")
    if not is_valid_phone(phone):
        raise HTTPException(400, "Phone must be 10 digits")
    if template not in TEMPLATES:
        raise HTTPException(400, "Template not found")

    # save photo if uploaded
    photo_path = None
    if photo:
        temp_dir = tempfile.mkdtemp()
        photo_path = os.path.join(temp_dir, f"{uuid.uuid4()}_{photo.filename}")
        with open(photo_path, "wb") as buffer:
            shutil.copyfileobj(photo.file, buffer)

    # grammar correction (profile_summary only for now)

    matches = tool.check(profile_summary)
    profile_summary = language_tool_python.utils.correct(profile_summary, matches)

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

    out_file = os.path.join(tempfile.gettempdir(), f"{uuid.uuid4()}_resume.pdf")
    c = canvas.Canvas(out_file, pagesize=A4)
    draw_resume(c, TEMPLATES[template], data, photo_path)
    c.save()

    return FileResponse(out_file, filename=f"{full_name}_Resume.pdf")
