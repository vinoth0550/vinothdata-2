# # updatedresumemaker.py

# import tkinter as tk
# from tkinter import messagebox, filedialog
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from textwrap import wrap
# import os
# import webbrowser

# # === NEW: Font registration ===
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont

# # Path to Windows fonts
# FONTS_DIR = r"C:\Windows\Fonts"

# # Map friendly font names to TTF files
# FONT_MAP = {
#     "arial": "arial.ttf",
#     "arial-bold": "arialbd.ttf",
#     "calibri": "calibri.ttf",
#     "calibri-bold": "calibrib.ttf",
#     "times-roman": "times.ttf",
#     "times-bold": "timesbd.ttf",
#     "helvetica": None,
#     "helvetica-bold": None
# }

# def register_font_by_name(user_font):
#     """Register a font if possible, return the final usable font name."""
#     font_lower = user_font.lower()
#     if font_lower in FONT_MAP:
#         file_name = FONT_MAP[font_lower]
#         if file_name:
#             font_path = os.path.join(FONTS_DIR, file_name)
#             if os.path.exists(font_path):
#                 try:
#                     pdfmetrics.registerFont(TTFont(user_font, font_path))
#                     return user_font
#                 except Exception:
#                     pass
#         else:
#             return user_font  # built-in font
#     return "Helvetica"  # fallback

# def register_all_fonts():
#     for font_name, file_name in FONT_MAP.items():
#         if file_name:
#             font_path = os.path.join(FONTS_DIR, file_name)
#             if os.path.exists(font_path):
#                 try:
#                     pdfmetrics.registerFont(TTFont(font_name, font_path))
#                 except:
#                     pass

# register_all_fonts()

# # === Global variable for profile photo ===
# profile_photo_path = None

# # === Templates ===
# TEMPLATES = {
#     "Professional Blue": {
#         "primary": colors.HexColor("#2C3E50"),
#         "secondary": colors.HexColor("#3498DB"),
#         "accent": colors.HexColor("#E74C3C"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#F5F5F5"),
#         "bullet": None,
#         "sidebar_width": 0.25,
#         "font_name": "calibri",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9},
#         "line_spacing": 1.15,
#         "section_spacing": 12
#     },
#     "Modern Green": {
#         "primary": colors.HexColor("#27AE60"),
#         "secondary": colors.HexColor("#2ECC71"),
#         "accent": colors.HexColor("#E67E22"),
#         "text": colors.HexColor("#333333"),
#         "sidebar_bg": colors.HexColor("#ECF0F1"),
#         "bullet": None,
#         "sidebar_width": 0.25,
#         "font_name": "calibri",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9},
#         "line_spacing": 1.15,
#         "section_spacing": 12
#     },
#     "Classic Black": {
#         "primary": colors.black,
#         "secondary": colors.HexColor("#555555"),
#         "accent": colors.HexColor("#777777"),
#         "text": colors.black,
#         "sidebar_bg": colors.white,
#         "bullet": None,
#         "sidebar_width": 0.3,
#         "font_name": "Times-Roman",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9},
#         "line_spacing": 1.1,
#         "section_spacing": 10
#     },
#     "Creative Teal": {
#         "primary": colors.HexColor("#12A89D"),
#         "secondary": colors.HexColor("#16C2B3"),
#         "accent": colors.HexColor("#3B3B3B"),
#         "text": colors.HexColor("#222222"),
#         "sidebar_bg": colors.HexColor("#F8F9FA"),
#         "bullet": None,
#         "sidebar_width": 0.22,
#         "font_name": "arial",
#         "font_sizes": {"title": 20, "header": 13, "body": 11, "small": 9},
#         "line_spacing": 1.25,
#         "section_spacing": 14
#     }
# }

# def upload_photo():
#     global profile_photo_path
#     profile_photo_path = filedialog.askopenfilename(
#         filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")],
#         title="Select Profile Photo"
#     )
#     if profile_photo_path:
#         messagebox.showinfo("Success", "Profile photo selected successfully!")

# def wrap_sidebar_text(c, text, font_name, font_size, sidebar_width_pts, margin_left):
#     """Wrap text so it never exceeds sidebar width."""
#     max_width = sidebar_width_pts - margin_left - 5
#     words = text.split()
#     lines = []
#     current_line = ""
#     for word in words:
#         test_line = current_line + (" " if current_line else "") + word
#         if c.stringWidth(test_line, font_name, font_size) <= max_width:
#             current_line = test_line
#         else:
#             lines.append(current_line)
#             current_line = word
#     if current_line:
#         lines.append(current_line)
#     return lines

# def generate_pdf_resume():
#     name = entry_name.get().strip()
#     email = entry_email.get().strip()
#     phone = entry_phone.get().strip()
#     user_font = entry_font.get().strip()

#     if not name or not email or not phone:
#         messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
#         return

#     summary = text_summary.get("1.0", tk.END).strip()
#     education = text_education.get("1.0", tk.END).strip()
#     skills = text_skills.get("1.0", tk.END).strip()
#     experience = text_experience.get("1.0", tk.END).strip()
#     languages = text_languages.get("1.0", tk.END).strip()
#     certificates = text_certificates.get("1.0", tk.END).strip()
#     awards = text_awards.get("1.0", tk.END).strip()
#     interests = text_interests.get("1.0", tk.END).strip()

#     template_name = template_choice.get()
#     style = TEMPLATES[template_name]

#     if user_font:
#         style["font_name"] = register_font_by_name(user_font)

#     default_filename = f"{name.replace('_', ' ')}_{template_name}_Resume.pdf"
#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".pdf",
#         filetypes=[("PDF Files", "*.pdf")],
#         initialfile=default_filename,
#         title="Save Resume As"
#     )

#     if not file_path:
#         return

#     try:
#         c = canvas.Canvas(file_path, pagesize=A4)
#         draw_resume(c, style, name, email, phone, summary, education,
#                     skills, experience, languages, certificates, awards, interests)
#         c.save()
#         messagebox.showinfo("Success", f"Resume saved to:\n{file_path}")
#         if messagebox.askyesno("Open PDF", "Would you like to open it?"):
#             webbrowser.open_new(file_path)
#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to generate PDF:\n{str(e)}")

# def draw_resume(c, style, name, email, phone, summary, education, skills,
#                 experience, languages, certificates, awards, interests):

#     width, height = A4
#     margin = 40
#     sidebar_width = width * style["sidebar_width"]
#     y_position = height - margin
#     page_number = 1

#     font_name = style["font_name"]
#     title_size = style["font_sizes"]["title"]
#     header_size = style["font_sizes"]["header"]
#     body_size = style["font_sizes"]["body"]
#     small_size = style["font_sizes"]["small"]

#     def check_page_break(required_space):
#         nonlocal y_position, page_number
#         if y_position < margin + required_space:
#             draw_footer()
#             c.showPage()
#             page_number += 1
#             y_position = height - margin
#             draw_sidebar()
#             draw_header()

#     def draw_sidebar():
#         c.setFillColor(style["sidebar_bg"])
#         c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
#         sidebar_x = margin / 2
#         sidebar_y = height - margin

#         if profile_photo_path and os.path.exists(profile_photo_path):
#             try:
#                 photo_size = 80
#                 c.drawImage(profile_photo_path,
#                             sidebar_x, sidebar_y - photo_size - 10,
#                             width=photo_size, height=photo_size, mask='auto')
#                 sidebar_y -= photo_size + 20
#             except:
#                 pass

#         c.setFont(f"{font_name}-Bold", header_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_x, sidebar_y, "CONTACT")
#         sidebar_y -= header_size + 5

#         c.setFont(font_name, body_size)
#         c.setFillColor(style["text"])
#         for line in wrap_sidebar_text(c, email, font_name, body_size, sidebar_width, sidebar_x):
#             c.drawString(sidebar_x, sidebar_y, line)
#             sidebar_y -= body_size + 2
#         for line in wrap_sidebar_text(c, phone, font_name, body_size, sidebar_width, sidebar_x):
#             c.drawString(sidebar_x, sidebar_y, line)
#             sidebar_y -= body_size + 2
#         sidebar_y -= 10

#         def draw_sidebar_section(title, content):
#             nonlocal sidebar_y
#             check_page_break(50)
#             c.setFont(f"{font_name}-Bold", header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sidebar_x, sidebar_y, title.upper())
#             sidebar_y -= header_size + 5
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
#             for line in wrap_sidebar_text(c, content, font_name, body_size, sidebar_width, sidebar_x + 5):
#                 c.drawString(sidebar_x + 5, sidebar_y, line)
#                 sidebar_y -= body_size + 2
#             sidebar_y -= 8

#         if skills:
#             draw_sidebar_section("Skills", skills)
#         if languages:
#             draw_sidebar_section("Languages", languages)
#         if certificates:
#             draw_sidebar_section("Certifications", certificates)

#     def draw_header():
#         nonlocal y_position
#         c.setFont(f"{font_name}-Bold", title_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_width + margin, y_position, name.upper())
#         y_position -= title_size + 5
#         c.setFont(font_name, body_size)
#         c.setFillColor(style["secondary"])
#         c.drawString(sidebar_width + margin, y_position, email)
#         y_position -= body_size + 2
#         c.drawString(sidebar_width + margin, y_position, phone)
#         y_position -= body_size + 15

#     def draw_footer():
#         c.setFont(font_name, small_size)
#         c.setFillColor(style["secondary"])
#         footer_text = f"Page {page_number}"
#         text_width = c.stringWidth(footer_text, font_name, small_size)
#         c.drawString((width - text_width) / 2, 20, footer_text)

#     def draw_section(title, content):
#         nonlocal y_position
#         required_space = header_size + style["section_spacing"] + \
#             (len(wrap(content, 70)) * (body_size + 2))
#         check_page_break(required_space)
#         c.setFont(f"{font_name}-Bold", header_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_width + margin, y_position, title.upper())
#         y_position -= header_size + 5
#         c.setFont(font_name, body_size)
#         c.setFillColor(style["text"])
#         for line in wrap(content, 70):
#             check_page_break(body_size + 2)
#             c.drawString(sidebar_width + margin + 5, y_position, line)
#             y_position -= body_size + 2
#         y_position -= style["section_spacing"]

#     draw_sidebar()
#     draw_header()
#     if summary:
#         draw_section("Profile Summary", summary)
#     if experience:
#         draw_section("Work Experience", experience)
#     if education:
#         draw_section("Education", education)
#     if awards:
#         draw_section("Awards & Honors", awards)
#     if interests:
#         draw_section("Interests", interests)
#     draw_footer()

# # === GUI ===
# root = tk.Tk()
# root.title("Professional Resume Builder")
# root.geometry("800x900")

# root.grid_columnconfigure(0, weight=1)
# root.grid_columnconfigure(1, weight=3)
# root.grid_rowconfigure(0, weight=0)
# for i in range(1, 13):
#     root.grid_rowconfigure(i, weight=1)

# control_frame = tk.Frame(root, padx=10, pady=10)
# control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

# tk.Button(control_frame, text="Upload Photo", command=upload_photo,
#           bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
# tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)
# template_choice = tk.StringVar(value="Professional Blue")
# tk.OptionMenu(control_frame, template_choice, *TEMPLATES.keys()).pack(side=tk.LEFT, padx=5)
# tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
#           bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

# labels = [
#     "Full Name*", "Email*", "Phone*", "Font Name",
#     "Profile Summary", "Education", "Skills",
#     "Work Experience", "Languages", "Certifications",
#     "Awards & Honors", "Interests"
# ]

# entries = []
# for i, label_text in enumerate(labels):
#     tk.Label(root, text=label_text, anchor="e").grid(row=i+1, column=0, sticky="nsew", padx=10, pady=5)
#     if label_text in ["Full Name*", "Email*", "Phone*", "Font Name"]:
#         entry = tk.Entry(root, width=50)
#         entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
#     else:
#         entry = tk.Text(root, height=4, width=50, wrap=tk.WORD)
#         entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
#     entries.append(entry)

# (entry_name, entry_email, entry_phone, entry_font,
#  text_summary, text_education, text_skills, text_experience,
#  text_languages, text_certificates, text_awards, text_interests) = entries

# root.mainloop()






# # #         last updated version with auto font converter option        # # #


# # Updated appfontchanged.py
# import tkinter as tk
# from tkinter import messagebox, filedialog
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from textwrap import wrap
# import os
# import webbrowser
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont

# # Path to Windows fonts
# FONTS_DIR = r"C:\Windows\Fonts"

# FONT_MAP = {
#     "Arial": "arial.ttf",
#     "Arial-Bold": "arialbd.ttf",
#     "Calibri": "calibri.ttf",
#     "Calibri-Bold": "calibrib.ttf",
#     "Times-Roman": "times.ttf",
#     "Times-Bold": "timesbd.ttf",
#     "Helvetica": None,
#     "Helvetica-Bold": None
# }

# def register_all_fonts():
#     for font_name, file_name in FONT_MAP.items():
#         if file_name:
#             font_path = os.path.join(FONTS_DIR, file_name)
#             if os.path.exists(font_path):
#                 try:
#                     pdfmetrics.registerFont(TTFont(font_name, font_path))
#                 except Exception as e:
#                     print(f"Failed to register {font_name}: {e}")

# register_all_fonts()

# profile_photo_path = None

# TEMPLATES = {
#     "Professional Blue": {
#         "primary": colors.HexColor("#2C3E50"),
#         "secondary": colors.HexColor("#3498DB"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#F5F5F5"),
#         "sidebar_width": 0.25,
#         "font_name": "Calibri",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9}
#     },
#     "Modern Green": {
#         "primary": colors.HexColor("#27AE60"),
#         "secondary": colors.HexColor("#2ECC71"),
#         "text": colors.HexColor("#333333"),
#         "sidebar_bg": colors.HexColor("#ECF0F1"),
#         "sidebar_width": 0.25,
#         "font_name": "Calibri",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9}
#     },
#     "Classic Black": {
#         "primary": colors.black,
#         "secondary": colors.HexColor("#555555"),
#         "text": colors.black,
#         "sidebar_bg": colors.white,
#         "sidebar_width": 0.3,
#         "font_name": "Times-Roman-",
#         "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9}
#     },
#     "Creative Teal": {
#         "primary": colors.HexColor("#12A89D"),
#         "secondary": colors.HexColor("#16C2B3"),
#         "text": colors.HexColor("#222222"),
#         "sidebar_bg": colors.HexColor("#F8F9FA"),
#         "sidebar_width": 0.22,
#         "font_name": "Arial",
#         "font_sizes": {"title": 20, "header": 13, "body": 11, "small": 9}
#     }
# }

# def upload_photo():
#     global profile_photo_path
#     profile_photo_path = filedialog.askopenfilename(
#         filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")],
#         title="Select Profile Photo"
#     )
#     if profile_photo_path:
#         messagebox.showinfo("Success", "Profile photo selected successfully!")

# def wrap_text_dynamic(c, text, font_name, font_size, max_width):
#     lines = []
#     for paragraph in text.split("\n"):
#         if not paragraph.strip():
#             lines.append("")
#             continue
#         words = paragraph.split(" ")
#         line = ""
#         for word in words:
#             if c.stringWidth(line + " " + word, font_name, font_size) <= max_width:
#                 line = (line + " " + word).strip()
#             else:
#                 if not line:
#                     while c.stringWidth(word, font_name, font_size) > max_width and font_size > 6:
#                         font_size -= 1
#                     line = word
#                     lines.append(line)
#                     line = ""
#                 else:
#                     lines.append(line)
#                     line = word
#         if line:
#             lines.append(line)
#     return lines

# def generate_pdf_resume():
#     style = TEMPLATES[template_choice.get()]
#     font_name = style["font_name"]

#     if font_name not in pdfmetrics.getRegisteredFontNames():
#         font_name = "Helvetica"
#         style["font_name"] = "Helvetica"

#     data = {label: entries[i].get().strip() if isinstance(entries[i], tk.Entry)
#             else entries[i].get("1.0", tk.END).strip()
#             for i, label in enumerate(labels)}

#     if not data["Full Name*"] or not data["Email*"] or not data["Phone*"]:
#         messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
#         return

#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".pdf",
#         filetypes=[("PDF Files", "*.pdf")],
#         initialfile=f"{data['Full Name*']}_{template_choice.get()}_Resume.pdf"
#     )
#     if not file_path:
#         return

#     try:
#         c = canvas.Canvas(file_path, pagesize=A4)
#         draw_resume(c, style, data)
#         c.save()
#         messagebox.showinfo("Success", f"Resume saved to:\n{file_path}")
#         if messagebox.askyesno("Open PDF", "Would you like to open it?"):
#             webbrowser.open_new(file_path)
#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to generate PDF:\n{e}")

# def draw_resume(c, style, data):
#     width, height = A4
#     margin = 40
#     sidebar_width = width * style["sidebar_width"]
#     y_position = height - margin
#     font_name = style["font_name"]

#     title_size = style["font_sizes"]["title"]
#     header_size = style["font_sizes"]["header"]
#     body_size = style["font_sizes"]["body"]

#     def draw_sidebar():
#         c.setFillColor(style["sidebar_bg"])
#         c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
#         sx = margin / 2
#         sy = height - margin

#         if profile_photo_path and os.path.exists(profile_photo_path):
#             photo_size = 80
#             c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
#             sy -= photo_size + 15

#         for section in ["Email*", "Phone*", "Skills", "Languages", "Certifications"]:
#             if data[section]:
#                 c.setFont(font_name, header_size)
#                 c.setFillColor(style["primary"])
#                 c.drawString(sx, sy, section.replace("*", "").upper())
#                 sy -= header_size + 3
#                 c.setFont(font_name, body_size)
#                 c.setFillColor(style["text"])
#                 lines = wrap_text_dynamic(c, data[section], font_name, body_size, sidebar_width - sx - 5)
#                 for line in lines:
#                     c.drawString(sx, sy, line)
#                     sy -= body_size + 1
#                 sy -= 5

#     def draw_main():
#         nonlocal y_position
#         c.setFont(f"{font_name}-Bold", title_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_width + margin, y_position, data["Full Name*"].upper())
#         y_position -= title_size + 5

#         for section in ["Profile Summary", "Work Experience", "Education", "Awards & Honors", "Interests"]:
#             if data[section]:
#                 c.setFont(font_name, header_size)
#                 c.setFillColor(style["primary"])
#                 c.drawString(sidebar_width + margin, y_position, section.upper())
#                 y_position -= header_size + 3
#                 c.setFont(font_name, body_size)
#                 c.setFillColor(style["text"])
#                 lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2*margin)
#                 for line in lines:
#                     c.drawString(sidebar_width + margin, y_position, line)
#                     y_position -= body_size + 1
#                 y_position -= 5

#     draw_sidebar()
#     draw_main()

# root = tk.Tk()
# root.title("Professional Resume Builder")
# root.geometry("800x900")

# root.grid_columnconfigure(0, weight=1)
# root.grid_columnconfigure(1, weight=3)

# control_frame = tk.Frame(root, padx=10, pady=10)
# control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

# tk.Button(control_frame, text="Upload Photo", command=upload_photo,
#           bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
# tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)
# template_choice = tk.StringVar(value="Professional Blue")
# tk.OptionMenu(control_frame, template_choice, *TEMPLATES.keys()).pack(side=tk.LEFT, padx=5)
# tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
#           bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

# labels = ["Full Name*", "Email*", "Phone*", "Profile Summary", "Education", "Skills",
#           "Work Experience", "Languages", "Certifications", "Awards & Honors", "Interests"]

# entries = []
# for i, label_text in enumerate(labels):
#     tk.Label(root, text=label_text, anchor="e").grid(row=i+1, column=0, sticky="nsew", padx=10, pady=5)
#     if label_text.endswith("*"):
#         entry = tk.Entry(root, width=50)
#     else:
#         entry = tk.Text(root, height=4, width=50, wrap=tk.WORD)
#     entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
#     entries.append(entry)

# root.mainloop()

####           THIS IS THE UPDATED CODE FOR EVEN SPACE FOR VERY FIELD.            ####

import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import webbrowser

# Path to Windows fonts
FONTS_DIR = r"C:\\Windows\\Fonts"

FONT_MAP = {
    "Arial": "arial.ttf",
    "Arial-Bold": "arialbd.ttf",
    "Calibri": "calibri.ttf",
    "Calibri-Bold": "calibrib.ttf",
    "Times-Roman": "times.ttf",
    "Times-Bold": "timesbd.ttf",
    "Helvetica": None,
    "Helvetica-Bold": None
}

def register_all_fonts():
    for font_name, file_name in FONT_MAP.items():
        if file_name:
            font_path = os.path.join(FONTS_DIR, file_name)
            if os.path.exists(font_path):
                try:
                    pdfmetrics.registerFont(TTFont(font_name, font_path))
                except Exception as e:
                    print(f"Failed to register {font_name}: {e}")

register_all_fonts()

profile_photo_path = None

# Templates with padding and font ranges
TEMPLATES = {
    "Professional Blue": {
        "primary": colors.HexColor("#2C3E50"),
        "secondary": colors.HexColor("#3498DB"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F5F5F5"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 12, "paragraph": 4},
        "font_range": {"min": 9, "max": 13}
    },
    "Modern Green": {
        "primary": colors.HexColor("#27AE60"),
        "secondary": colors.HexColor("#2ECC71"),
        "text": colors.HexColor("#333333"),
        "sidebar_bg": colors.HexColor("#ECF0F1"),
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 14, "paragraph": 5},
        "font_range": {"min": 10, "max": 14}
    },
    "Classic Black": {
        "primary": colors.black,
        "secondary": colors.HexColor("#555555"),
        "text": colors.black,
        "sidebar_bg": colors.white,
        "sidebar_width": 0.3,
        "font_name": "Times-Roman",
        "font_sizes": {"title": 18, "header": 12, "body": 11},
        "spacing": {"section": 10, "paragraph": 3},
        "font_range": {"min": 9, "max": 12}
    },
    "Creative Teal": {
        "primary": colors.HexColor("#12A89D"),
        "secondary": colors.HexColor("#16C2B3"),
        "text": colors.HexColor("#222222"),
        "sidebar_bg": colors.HexColor("#F8F9FA"),
        "sidebar_width": 0.22,
        "font_name": "Arial",
        "font_sizes": {"title": 20, "header": 13, "body": 11},
        "spacing": {"section": 16, "paragraph": 6},
        "font_range": {"min": 11, "max": 15}
    }
}

def upload_photo():
    global profile_photo_path
    profile_photo_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")],
        title="Select Profile Photo"
    )
    if profile_photo_path:
        messagebox.showinfo("Success", "Profile photo selected successfully!")

def wrap_text_dynamic(c, text, font_name, font_size, max_width):
    lines = []
    for paragraph in text.split("\n"):
        if not paragraph.strip():
            lines.append("")
            continue
        words = paragraph.split(" ")
        line = ""
        for word in words:
            if c.stringWidth(line + " " + word, font_name, font_size) <= max_width:
                line = (line + " " + word).strip()
            else:
                if not line:
                    while c.stringWidth(word, font_name, font_size) > max_width and font_size > 6:
                        font_size -= 1
                    line = word
                    lines.append(line)
                    line = ""
                else:
                    lines.append(line)
                    line = word
        if line:
            lines.append(line)
    return lines

def generate_pdf_resume():
    style = TEMPLATES[template_choice.get()]
    font_name = style["font_name"]

    # Fallback font
    if font_name not in pdfmetrics.getRegisteredFontNames():
        font_name = "Helvetica"
        style["font_name"] = "Helvetica"

    data = {label: entries[i].get().strip() if isinstance(entries[i], tk.Entry)
            else entries[i].get("1.0", tk.END).strip()
            for i, label in enumerate(labels)}

    # Ensure required fields
    if not data["Full Name*"] or not data["Email*"] or not data["Phone*"]:
        messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile=f"{data['Full Name*']}_{template_choice.get()}_Resume.pdf"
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

def draw_resume(c, style, data):
    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]
    y_position = height - margin
    font_name = style["font_name"]

    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]

    section_gap = style["spacing"]["section"]
    paragraph_gap = style["spacing"]["paragraph"]

    # Sidebar
    def draw_sidebar():
        c.setFillColor(style["sidebar_bg"])
        c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
        sx = margin / 2
        sy = height - margin

        # Profile photo
        if profile_photo_path and os.path.exists(profile_photo_path):
            photo_size = 80
            c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
            sy -= photo_size + section_gap

        for section in ["Email*", "Phone*", "Skills", "Languages", "Certifications"]:
            if data[section]:
                c.setFont(font_name, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sx, sy, section.replace("*", "").upper())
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
        nonlocal y_position
        c.setFont(f"{font_name}-Bold" if f"{font_name}-Bold" in pdfmetrics.getRegisteredFontNames() else font_name, title_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_width + margin, y_position, data["Full Name*"].upper())
        y_position -= title_size + section_gap

        for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:    ######
            if data[section]:
                c.setFont(font_name, header_size)
                c.setFillColor(style["primary"])
                c.drawString(sidebar_width + margin, y_position, section.upper())
                y_position -= header_size + paragraph_gap
                c.setFont(font_name, body_size)
                c.setFillColor(style["text"])
                lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2*margin)
                for line in lines:
                    c.drawString(sidebar_width + margin, y_position, line)
                    y_position -= body_size + paragraph_gap
                y_position -= section_gap

    draw_sidebar()
    draw_main()

# GUI
root = tk.Tk()
root.title("Professional Resume Builder")
root.geometry("800x900")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=3)

control_frame = tk.Frame(root, padx=10, pady=10)
control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

tk.Button(control_frame, text="Upload Photo", command=upload_photo,
          bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)
template_choice = tk.StringVar(value="Professional Blue")
tk.OptionMenu(control_frame, template_choice, *TEMPLATES.keys()).pack(side=tk.LEFT, padx=5)
tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
          bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

labels = ["Full Name*", "Email*", "Phone*", "Profile Summary", "Education", "Skills",
          "Work Experience", "Languages", "Certifications", "Interests"]

entries = []
for i, label_text in enumerate(labels):
    tk.Label(root, text=label_text, anchor="e").grid(row=i+1, column=0, sticky="nsew", padx=10, pady=5)
    if label_text.endswith("*"):
        entry = tk.Entry(root, width=50)
    else:
        entry = tk.Text(root, height=4, width=50, wrap=tk.WORD)
    entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
    entries.append(entry)

root.mainloop()
