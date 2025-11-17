  # modtemp.py
# Final working code:
# - Email & 10-digit phone validation
# - 10 original ATS-friendly templates 
# - Modern templates with flat minimalist vector icons 
# - Clean header underline (under text only), 8pt header spacing, 10–12pt section spacing
# - Live grammar correction (LanguageTool)
# - "All Templates" one-click export

import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
import os
import webbrowser
import language_tool_python
import re

# Detect fonts folder (Windows)
FONTS_DIR = r"C:\Windows\Fonts"

# Font mapping to actual file names
FONT_MAP = {
    "Arial": "arial.ttf",
    "Arial-Bold": "arialbd.ttf",
    "Calibri": "calibri.ttf",
    "Calibri-Bold": "calibrib.ttf",
    "Times-Roman": "times.ttf",
    "Times-Bold": "timesbd.ttf",
    "Cambria": "cambria.ttf",
    "Cambria-Bold": "cambriab.ttf",
    "Garamond": "garamond.ttf",
    "Garamond-Bold": "garamond-bold.ttf",
    "Georgia": "georgia.ttf",
    "Georgia-Bold": "georgiab.ttf",
    "Tahoma": "tahoma.ttf",
    "Tahoma-Bold": "tahomabd.ttf",
    "Verdana": "verdana.ttf",
    "Verdana-Bold": "verdanab.ttf",
    "TrebuchetMS": "trebuc.ttf",
    "TrebuchetMS-Bold": "trebucbd.ttf"
}

def register_all_fonts():
    for font_name, file_name in FONT_MAP.items():
        font_path = os.path.join(FONTS_DIR, file_name)
        if not os.path.exists(font_path):
            continue
        try:
            pdfmetrics.registerFont(TTFont(font_name, font_path))
        except Exception as e:
            print(f"Failed to register {font_name}: {e}")

register_all_fonts()

profile_photo_path = None

# ===== Templates =====
TEMPLATES = {

    # ORIGINAL TEMPLATES 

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
    },
    "Modern Green": {
        "primary": colors.HexColor("#27AE60"),
        "secondary": colors.HexColor("#2ECC71"),
        "text": colors.HexColor("#333333"),
        "sidebar_bg": colors.HexColor("#ECF0F1"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 14, "paragraph": 5}
    },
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
    },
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
    },
    "Elegant Cambria": {
        "primary": colors.HexColor("#1A1A1A"),
        "secondary": colors.HexColor("#666666"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#FAFAFA"),
        "sidebar_width": 0.26,
        "font_name": "Cambria",
        "font_name_bold": "Cambria-Bold",
        "font_sizes": {"title": 19, "header": 13, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Refined Garamond": {
        "primary": colors.HexColor("#2E2E2E"),
        "secondary": colors.HexColor("#4F4F4F"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#FDFDFD"),
        "sidebar_width": 0.25,
        "font_name": "Garamond",
        "font_name_bold": "Garamond-Bold",
        "font_sizes": {"title": 20, "header": 13, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Professional Georgia": {
        "primary": colors.HexColor("#1F1F1F"),
        "secondary": colors.HexColor("#3D3D3D"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#FFFFFF"),
        "sidebar_width": 0.27,
        "font_name": "Georgia",
        "font_name_bold": "Georgia-Bold",
        "font_sizes": {"title": 19, "header": 13, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Corporate Tahoma": {
        "primary": colors.HexColor("#202020"),
        "secondary": colors.HexColor("#585858"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F7F7F7"),
        "sidebar_width": 0.25,
        "font_name": "Tahoma",
        "font_name_bold": "Tahoma-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Minimal Verdana": {
        "primary": colors.HexColor("#181818"),
        "secondary": colors.HexColor("#4A4A4A"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#FBFBFB"),
        "sidebar_width": 0.25,
        "font_name": "Verdana",
        "font_name_bold": "Verdana-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Sleek Trebuchet": {
        "primary": colors.HexColor("#202020"),
        "secondary": colors.HexColor("#5C5C5C"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#FDFDFD"),
        "sidebar_width": 0.25,
        "font_name": "TrebuchetMS",
        "font_name_bold": "TrebuchetMS-Bold",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4}
    },
    "Two-Tone Highlight": {
        "primary": colors.HexColor("#1A1A1A"),
        "secondary": colors.HexColor("#0B3D91"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F7F9FB"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 20, "header": 13, "body": 11},
        "spacing": {"section": 14, "paragraph": 5}
    },

    # MODERN LAYOUTS (vector icons)
    "Modern Sidebar Blue": {
        "primary": colors.HexColor("#0B3D91"),
        "secondary": colors.HexColor("#2E86DE"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F4F7FB"),
        "sidebar_width": 0.28,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 22, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4},
        "layout": "modern_sidebar",
        "use_icons": True
    },
    "Modern Sidebar Green": {
        "primary": colors.HexColor("#1E8449"),
        "secondary": colors.HexColor("#27AE60"),
        "text": colors.HexColor("#222222"),
        "sidebar_bg": colors.HexColor("#F3FBF6"),
        "sidebar_width": 0.28,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 22, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4},
        "layout": "modern_sidebar",
        "use_icons": True
    },
    "Modern Sidebar Gray": {
        "primary": colors.HexColor("#2C3E50"),
        "secondary": colors.HexColor("#95A5A6"),
        "text": colors.HexColor("#2B2B2B"),
        "sidebar_bg": colors.HexColor("#F7F7F7"),
        "sidebar_width": 0.28,
        "font_name": "Calibri",
        "font_name_bold": "Calibri-Bold",
        "font_sizes": {"title": 22, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4},
        "layout": "modern_sidebar",
        "use_icons": True
    }
    
}

# ===== Photo upload =====
def upload_photo():
    global profile_photo_path
    profile_photo_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")],
        title="Select Profile Photo"
    )
    if profile_photo_path:
        messagebox.showinfo("Success", "Profile photo selected successfully!")

# ===== Text wrapping =====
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
                if not line:
                    while c.stringWidth(word, font_name, font_size) > max_width and font_size > 6:
                        font_size -= 1
                        c.setFont(font_name, font_size)
                    lines.append(word)
                    line = ""
                else:
                    lines.append(line)
                    line = word
        if line:
            lines.append(line)
    return lines

# ===== Validation =====
EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
def is_valid_email(email):
    return re.match(EMAIL_REGEX, email) is not None

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def sanitize_filename(name: str) -> str:
    safe = re.sub(r'[\\/*?:"<>|]+', "_", name).strip()
    return safe if safe else "resume"

# ===== Header helper (underline under text only, +8pt gap) =====
def draw_header_with_underline(c, x, y, text, color, font_bold, header_size, underline_height=1.5, gap_after=8):
    c.setFont(font_bold, header_size)
    c.setFillColor(color)
    c.drawString(x, y, text.upper())
    text_w = c.stringWidth(text.upper(), font_bold, header_size)
    y_line = y - (header_size * 0.28)
    c.setFillColor(color)
    c.rect(x, y_line, text_w, underline_height, fill=True, stroke=False)
    return y_line - gap_after

# ===== Flat minimalist vector icons (transparent, no images) =====
# Each icon draws in a square of size `size` (typical "16px") with stroke only.


#  

# def draw_icon_email(c, x, y, size, color):
#     c.saveState()
#     c.setStrokeColor(color)
#     c.setLineWidth(1)
#     # Envelope
#     c.rect(x, y - size, size, size, stroke=1, fill=0)
#     c.line(x, y - size, x + size/2, y - size/2)
#     c.line(x + size, y - size, x + size/2, y - size/2)
#     c.restoreState()

# def draw_icon_phone(c, x, y, size, color):
#     c.saveState()
#     c.setStrokeColor(color)
#     c.setLineWidth(1)
#     # Simple handset
#     r = size * 0.2
#     c.arc(x, y - size + r, x + r*2, y - size + r*3, 90, 270)  # top curve
#     c.line(x + r, y - size + r*3, x + size - r, y - r)
#     c.arc(x + size - r*2, y - r*3, x + size, y - r, 270, 90)  # bottom curve
#     c.restoreState()

#

def draw_icon_email(c, x, y, size, color):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1)
    # Envelope
    c.rect(x, y - size, size, size, stroke=1, fill=0)
    c.line(x, y - size, x + size/2, y - size/2)
    c.line(x + size, y - size, x + size/2, y - size/2)
    c.restoreState()


# changed this for getting a uneven icon .

# def draw_icon_phone(c, x, y, size, color):
#     c.saveState()
#     c.setStrokeColor(color)
#     c.setLineWidth(1)
#     r = size * 0.2
#     c.arc(x, y - size + r, x + r*2, y - size + r*3, 90, 270)
#     c.line(x + r, y - size + r*3, x + size - r, y - r)
#     c.arc(x + size - r*2, y - r*3, x + size, y - r, 270, 90)
#     c.restoreState()

#

#
def draw_icon_phone(c, x, y, size, color):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1)

    # Outer circle
    c.circle(x + size/2, y - size/2, size/2)

    # Phone handset (simplified)
    cx, cy = x + size/2, y - size/2
    r = size * 0.35
    c.arc(cx - r, cy - r, cx + r, cy + r, 200, 140)  # curved handset shape

    c.restoreState()
#


def draw_icon_skills(c, x, y, size, color):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1)
    # Checkmark in a square
    c.rect(x, y - size, size, size, stroke=1, fill=0)
    c.line(x + size*0.25, y - size*0.6, x + size*0.45, y - size*0.35)
    c.line(x + size*0.45, y - size*0.35, x + size*0.75, y - size*0.7)
    c.restoreState()

def draw_icon_languages(c, x, y, size, color):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1)
    # Globe: circle + meridian + equator
    cx = x + size/2
    cy = y - size/2
    r = size/2
    c.circle(cx, cy, r)
    c.line(cx - r, cy, cx + r, cy)        # equator
    c.arc(cx - r*0.8, cy - r, cx + r*0.8, cy + r, 90, -180)  # meridian
    c.restoreState()

def draw_icon_certs(c, x, y, size, color):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(1)
    # Ribbon badge: circle + two tails
    cx = x + size/2
    cy = y - size*0.55
    r = size*0.35
    c.circle(cx, cy, r)
    c.line(cx - r*0.4, cy - r - 1, cx - r*0.9, cy - r*1.6)
    c.line(cx + r*0.4, cy - r - 1, cx + r*0.9, cy - r*1.6)
    c.restoreState()

ICON_DRAWERS = {
    "Email*": draw_icon_email,
    "Phone*": draw_icon_phone,
   # "Skills": draw_icon_skills,                                  {here just command the icon section 366-368}
   # "Languages": draw_icon_languages,
   # "Certifications": draw_icon_certs,
}

# ===== Modern layouts (vector icons) =====
def draw_modern_sidebar_layout(c, style, data):
    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]
    font_name = style["font_name"] if style["font_name"] in pdfmetrics.getRegisteredFontNames() else "Helvetica"
    font_bold = style["font_name_bold"] if style["font_name_bold"] in pdfmetrics.getRegisteredFontNames() else "Helvetica-Bold"

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]
    section_gap = style["spacing"]["section"]   # ~12pt
    paragraph_gap = style["spacing"]["paragraph"]  # ~4pt

    # Sidebar background
    c.setFillColor(style["sidebar_bg"])
    c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)

    # Accent bar at top of main area
    c.setFillColor(style["secondary"])
    c.rect(sidebar_width, height - 12, width - sidebar_width, 12, fill=True, stroke=False)

    # Name at top
    y = height - margin - 10
    c.setFont(font_bold, title_size)
    c.setFillColor(style["primary"])
    c.drawString(sidebar_width + margin, y, data["Full Name*"].upper())
    # Thin underline under name (short)
    name_w = c.stringWidth(data["Full Name*"].upper(), font_bold, title_size)
    c.setFillColor(style["secondary"])
    c.rect(sidebar_width + margin, y - (title_size * 0.35), min(220, name_w), 2, fill=True, stroke=False)
    y -= title_size + section_gap

    # Contact line (email | phone)
    c.setFont(font_name, body_size)
    c.setFillColor(style["text"])
    contact_line = []
    if data.get("Email*"):
        contact_line.append(data["Email*"])
    if data.get("Phone*"):
        contact_line.append(data["Phone*"])
    if contact_line:
        c.drawString(sidebar_width + margin, y, " | ".join(contact_line))
        y -= body_size + (section_gap * 0.6)

    # Main sections
    main_x = sidebar_width + margin
    main_width = width - sidebar_width - (2 * margin)
    for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
        if not data.get(section):
            continue      
        y = draw_header_with_underline(
            c, main_x, y, section, style["primary"], font_bold, header_size,
            underline_height=1.5, gap_after=8
        )
        c.setFont(font_name, body_size)
        c.setFillColor(style["text"])
        lines = wrap_text_dynamic(c, data[section], font_name, body_size, main_width)
        for line in lines:
            if y < 60:  # new page if needed
                c.showPage()
                # persistent accent on new page
                c.setFillColor(style["secondary"])
                c.rect(sidebar_width, height - 12, width - sidebar_width, 12, fill=True, stroke=False)
                y = height - margin
            c.drawString(main_x, y, line)
            y -= (body_size + paragraph_gap)
        y -= (section_gap - paragraph_gap)

    # Sidebar content with vector icons
    sx = margin * 0.5
    sy = height - margin - 20  # start near top
    icon_size = 16
    label_gap = 6
    block_gap = section_gap

    # Optional photo in sidebar
    if profile_photo_path and os.path.exists(profile_photo_path):
        photo_size = 80
        c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
        sy -= (photo_size + section_gap)

    side_sections = ["Email*", "Phone*", "Skills", "Languages", "Certifications"]
    for label in side_sections:
        content = data.get(label, "").strip()
        if not content:
            continue

        # Heading row with icon (align icon center to text cap-height)
        c.setFillColor(style["primary"])
        c.setFont(font_bold, header_size)

        # Draw icon (vector, transparent)


        # drawer = ICON_DRAWERS.get(label)
        # if drawer:
        #     # Baseline alignment: place icon so its vertical center is around the text middle
        #     icon_y = sy + header_size * 0.2
        #     drawer(c, sx, icon_y, icon_size, style["primary"])
        #     c.drawString(sx + icon_size + label_gap, sy, label.replace("*", "").upper())
        # else:
        #     c.drawString(sx, sy, label.replace("*", "").upper())




       # for icon center align purpose :

        drawer = ICON_DRAWERS.get(label)
        icon_size = 20  # smaller icons for minimal look
        if drawer:
    # Center the icon with the text line
            text_height = header_size
            icon_y = sy + (text_height - icon_size) / 2
            drawer(c, sx, icon_y + icon_size, icon_size, style["primary"])
            c.drawString(sx + icon_size + label_gap, sy, label.replace("*", "").upper())
        else:
            c.drawString(sx, sy, label.replace("*", "").upper())





        sy -= (header_size)  # header line
        sy = sy - 8          # fixed 8pt space after header (as requested)

        # Body text
        c.setFont(font_name, body_size)
        c.setFillColor(style["text"])
        wrap_w = sidebar_width - sx - 8
        lines = wrap_text_dynamic(c, content, font_name, body_size, wrap_w)
        for line in lines:
            c.drawString(sx, sy, line)
            sy -= (body_size + paragraph_gap)
        sy -= (block_gap - paragraph_gap)

def draw_modern_clean_layout(c, style, data):
    # Full-width modern, no sidebar; centered header band
    width, height = A4
    margin = 50
    font_name = style["font_name"] if style["font_name"] in pdfmetrics.getRegisteredFontNames() else "Helvetica"
    font_bold = style["font_name_bold"] if style["font_name_bold"] in pdfmetrics.getRegisteredFontNames() else "Helvetica-Bold"

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]
    section_gap = style["spacing"]["section"]
    paragraph_gap = style["spacing"]["paragraph"]

    # Header band
    c.setFillColor(style["secondary"])
    c.rect(0, height - 40, width, 40, fill=True, stroke=False)

    # Name (left aligned for ATS clarity)
    c.setFont(font_bold, title_size)
    c.setFillColor(colors.white)
    c.drawString(margin, height - 30, data["Full Name*"].upper())

    # Contact row under band
    y = height - margin - 10
    c.setFillColor(style["text"])
    c.setFont(font_name, body_size)
    contact = []
    if data.get("Email*"):
        contact.append(f"Email: {data['Email*']}")
    if data.get("Phone*"):
        contact.append(f"Phone: {data['Phone*']}")
    if contact:
        c.drawString(margin, y, "  |  ".join(contact))
    y -= (body_size + section_gap)

    # Sections
    main_x = margin
    main_w = width - 2 * margin
    for section in ["Profile Summary", "Work Experience", "Education", "Skills", "Languages", "Certifications", "Interests"]:
        if not data.get(section):
            continue
        y = draw_header_with_underline(
            c, main_x, y, section, style["primary"], font_bold, header_size,
            underline_height=1.5, gap_after=8
        )
        c.setFont(font_name, body_size)
        c.setFillColor(style["text"])
        lines = wrap_text_dynamic(c, data[section], font_name, body_size, main_w)
        for line in lines:
            if y < 60:
                c.showPage()
                # redraw header band on new page
                c.setFillColor(style["secondary"])
                c.rect(0, height - 40, width, 40, fill=True, stroke=False)
                c.setFont(font_bold, title_size)
                c.setFillColor(colors.white)
                c.drawString(margin, height - 30, data["Full Name*"].upper())
                y = height - margin - 10
            c.drawString(main_x, y, line)
            y -= (body_size + paragraph_gap)
        y -= (section_gap - paragraph_gap)

# ===== Original renderer  =====
def draw_original_layout(c, style, data):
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

    def draw_sidebar():
        c.setFillColor(style["sidebar_bg"])
        c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
        sx = margin / 2
        if profile_photo_path and os.path.exists(profile_photo_path):
            sy = height - margin
            photo_size = 80
            c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
            sy -= photo_size + section_gap
        else:
            sy = main_start_y
        for section in ["Email*", "Phone*", "Skills", "Languages", "Certifications"]:
            if data.get(section):
                c.setFont(font_name_bold, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sx, sy, section.replace("*", "").upper())
                sy -= header_size + paragraph_gap
                if not section.startswith("Email") and not section.startswith("Phone"):
                    sy -= body_size
                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, sidebar_width - sx - 5)
                for line in lines:
                    c.drawString(sx, sy, line)
                    sy -= body_size + paragraph_gap
                sy -= section_gap

    def draw_main():
        y_position = main_start_y
        c.setFont(font_name_bold, title_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_width + margin, y_position, data["Full Name*"].upper())
        y_position -= title_size + (section_gap * 2)
        for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
            if data.get(section):
                c.setFont(font_name_bold, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sidebar_width + margin, y_position, section.upper())
                y_position -= header_size + paragraph_gap
                y_position -= body_size
                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2 * margin)
                for line in lines:
                    c.drawString(sidebar_width + margin, y_position, line)
                    y_position -= body_size + paragraph_gap
                y_position -= section_gap * 1.5

    draw_sidebar()
    draw_main()

def draw_resume(c, style, data):
    # Route by layout flag for modern templates
    if style.get("layout") == "modern_sidebar":
        draw_modern_sidebar_layout(c, style, data)
        return
    if style.get("layout") == "modern_clean":
        draw_modern_clean_layout(c, style, data)
        return
    # Otherwise use the original renderer
    draw_original_layout(c, style, data)

# ===== PDF generation =====
def generate_pdf_resume():
    choice = template_choice.get()
    style = TEMPLATES.get(choice) if choice != "All Templates" else None

    data = {label: entries[i].get().strip() if isinstance(entries[i], tk.Entry)
            else entries[i].get("1.0", tk.END).strip()
            for i, label in enumerate(labels)}

    if not data["Full Name*"] or not data["Email*"] or not data["Phone*"]:
        messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
        return
    if not is_valid_email(data["Email*"]):
        messagebox.showerror("Invalid Email", "Please enter a valid email address.")
        return
    if not is_valid_phone(data["Phone*"]):
        messagebox.showerror("Invalid Phone", "Please enter a valid 10-digit phone number.")
        return

    # Export all templates at once
    if choice == "All Templates":
        out_dir = filedialog.askdirectory(title="Select folder to save all templates")
        if not out_dir:
            return
        name_base = sanitize_filename(data["Full Name*"])
        exported = []
        for t_name, t_style in TEMPLATES.items():
            try:
                file_path = os.path.join(out_dir, f"{name_base}_{t_name.replace(' ', '_')}.pdf")
                c = canvas.Canvas(file_path, pagesize=A4)
                draw_resume(c, t_style, data)
                c.save()
                exported.append(file_path)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate {t_name}:\n{e}")
                return
        messagebox.showinfo("Success", f"Exported {len(exported)} PDFs to:\n{out_dir}")
        if messagebox.askyesno("Open Folder", "Open the folder?"):
            webbrowser.open(out_dir)
        return

    # Single template save dialog
    initial_file = f"{sanitize_filename(data['Full Name*'])}_{choice.replace(' ', '_')}_Resume.pdf"
    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile=initial_file
    )
    if not file_path:
        return

    try:
        c = canvas.Canvas(file_path, pagesize=A4)
        draw_resume(c, style, data)
        c.save()
        messagebox.showinfo("Success", f"Resume saved to:\n{file_path}")
        if messagebox.askyesno("Open PDF", "Would you like to open it?"):
            webbrowser.open_new(file_path)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate PDF:\n{e}")

# ===== Placeholder Helper =====
def add_placeholder(entry, placeholder):
    entry.insert(0, placeholder)
    entry.config(fg="grey")
    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg="black")
    def on_focus_out(event):
        if not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg="grey")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)

# ===== GUI =====
root = tk.Tk()
root.title("Resume Builder")
root.geometry("800x900")

#

icon = tk.PhotoImage(file="icon.png")
root.iconphoto(True, icon)

#



control_frame = tk.Frame(root, padx=10, pady=10)
control_frame.pack(fill="x")

tk.Button(control_frame, text="Upload Photo", command=upload_photo,
          bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)

template_choice = tk.StringVar(value="Professional Blue")
template_options = ["All Templates"] + list(TEMPLATES.keys())
tk.OptionMenu(control_frame, template_choice, *template_options).pack(side=tk.LEFT, padx=5)

tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
          bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

form_canvas = tk.Canvas(root)
scrollbar = tk.Scrollbar(root, orient="vertical", command=form_canvas.yview)
scrollable_frame = tk.Frame(form_canvas)

scrollable_frame.bind("<Configure>", lambda e: form_canvas.configure(scrollregion=form_canvas.bbox("all")))
form_window = form_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
form_canvas.configure(yscrollcommand=scrollbar.set)

labels = ["Full Name*", "Email*", "Phone*", "Profile Summary", "Education", "Skills",
          "Work Experience", "Languages", "Certifications", "Interests"]

entries = []
for i, label_text in enumerate(labels):
    tk.Label(scrollable_frame, text=label_text, anchor="e").grid(row=i, column=0, sticky="nsew", padx=10, pady=5)
    if label_text.endswith("*"):
        entry = tk.Entry(scrollable_frame, width=50)
        if label_text == "Email*":
            add_placeholder(entry, "example@email.com")
        elif label_text == "Phone*":
            add_placeholder(entry, "9876543210")
    else:
        entry = tk.Text(scrollable_frame, height=4, width=50, wrap=tk.WORD)
    entry.grid(row=i, column=1, sticky="nsew", padx=10, pady=5)
    entries.append(entry)

form_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# ===== Grammar Correction =====
tool = language_tool_python.LanguageTool('en-US')
typing_timers = {}
def schedule_correction(widget):
    widget_index = entries.index(widget)
    if widget_index in typing_timers:
        root.after_cancel(typing_timers[widget_index])
    typing_timers[widget_index] = root.after(1000, lambda: auto_correct_text(widget))

def auto_correct_text(widget):
    try:
        widget_index = entries.index(widget)
        if labels[widget_index] in ["Full Name*", "Email*"]:
            return
        if isinstance(widget, tk.Entry):
            text = widget.get()
        else:
            text = widget.get("1.0", tk.END).strip()
        matches = tool.check(text)
        corrected = language_tool_python.utils.correct(text, matches)
        corrected = re.sub(r'([.?,]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), corrected)
        if corrected != text:
            if isinstance(widget, tk.Entry):
                widget.delete(0, tk.END)
                widget.insert(0, corrected)
            else:
                widget.delete("1.0", tk.END)
                widget.insert("1.0", corrected)
    except Exception as e:
        print("Correction error:", e)

for i, widget in enumerate(entries):
    if labels[i] not in ["Full Name*", "Email*"]:
        widget.bind("<KeyRelease>", lambda e, w=widget: schedule_correction(w))

root.mainloop()
