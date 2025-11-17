# # app_ats_mul_templates.py

# import tkinter as tk
# from tkinter import messagebox, filedialog
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4, letter
# from reportlab.lib import colors
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.platypus import Paragraph, Frame
# from textwrap import wrap
# import os
# import webbrowser

# # Global variable for profile photo
# profile_photo_path = None

# # Enhanced ATS-friendly templates with more styling options
# TEMPLATES = {
#     "Professional Blue": {
#         "primary": colors.HexColor("#2C3E50"),  # Dark blue
#         "secondary": colors.HexColor("#3498DB"),  # Medium blue
#         "accent": colors.HexColor("#E74C3C"),    # Red accent
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#F5F5F5"),
#         "bullet": "•",
#         "sidebar_width": 0.28,
#         "font_name": "Helvetica",
#         "font_sizes": {
#             "title": 18,
#             "header": 12,
#             "body": 10,
#             "small": 8
#         },
#         "line_spacing": 1.2,
#         "section_spacing": 15,
#         "ats_optimized": True
#     },
#     "Modern Green": {
#         "primary": colors.HexColor("#27AE60"),  # Green
#         "secondary": colors.HexColor("#2ECC71"),  # Light green
#         "accent": colors.HexColor("#E67E22"),    # Orange accent
#         "text": colors.HexColor("#333333"),
#         "sidebar_bg": colors.HexColor("#ECF0F1"),
#         "bullet": "➤",
#         "sidebar_width": 0.25,
#         "font_name": "Calibri",
#         "font_sizes": {
#             "title": 18,
#             "header": 12,
#             "body": 11,
#             "small": 9
#         },
#         "line_spacing": 1.15,
#         "section_spacing": 12,
#         "ats_optimized": True
#     },
#     "Classic Black": {
#         "primary": colors.black,
#         "secondary": colors.HexColor("#555555"),
#         "accent": colors.HexColor("#777777"),
#         "text": colors.black,
#         "sidebar_bg": colors.white,
#         "bullet": "▪",
#         "sidebar_width": 0.3,
#         "font_name": "Times-Roman",
#         "font_sizes": {
#             "title": 18,
#             "header": 12,
#             "body": 11,
#             "small": 9
#         },
#         "line_spacing": 1.1,
#         "section_spacing": 10,
#         "ats_optimized": True
#     },
#     "Creative Teal": {
#         "primary": colors.HexColor("#12A89D"),  # Teal
#         "secondary": colors.HexColor("#16C2B3"),  # Light teal
#         "accent": colors.HexColor("#3B3B3B"),    # Dark gray
#         "text": colors.HexColor("#222222"),
#         "sidebar_bg": colors.HexColor("#F8F9FA"),
#         "bullet": "►",
#         "sidebar_width": 0.22,
#         "font_name": "Arial",
#         "font_sizes": {
#             "title": 20,
#             "header": 13,
#             "body": 11,
#             "small": 9
#         },
#         "line_spacing": 1.25,
#         "section_spacing": 14,
#         "ats_optimized": True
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

# def wrap_text(text, width):
#     """Improved text wrapping function with better paragraph handling"""
#     lines = []
#     for paragraph in text.split('\n'):
#         if paragraph.strip():
#             wrapped = wrap(paragraph.strip(), width)
#             lines.extend(wrapped)
#         lines.append("")  # Add empty line between paragraphs
#     return lines

# def generate_pdf_resume():
#     """Main function to generate the PDF resume"""
#     # Get all input values
#     name = entry_name.get().strip()
#     email = entry_email.get().strip()
#     phone = entry_phone.get().strip()
    
#     # Validate required fields
#     if not name or not email or not phone:
#         messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
#         return
    
#     # Get other fields
#     summary = text_summary.get("1.0", tk.END).strip()
#     education = text_education.get("1.0", tk.END).strip()
#     skills = text_skills.get("1.0", tk.END).strip()
#     experience = text_experience.get("1.0", tk.END).strip()
#     languages = text_languages.get("1.0", tk.END).strip()
#     certificates = text_certificates.get("1.0", tk.END).strip()
#     awards = text_awards.get("1.0", tk.END).strip()
#     interests = text_interests.get("1.0", tk.END).strip()
    
#     # Get selected template
#     template_name = template_choice.get()
#     style = TEMPLATES[template_name]
    
#     # Ask for save location
#     default_filename = f"{name.replace('_', ' ')}{template_name}_Resume.pdf"

#     # default_filename = f"{name.replace(' ','_')}_Resume.pdf"
#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".pdf",
#         filetypes=[("PDF Files", "*.pdf")],
#         initialfile=default_filename,
#         title="Save Resume As"
#     )
    
#     if not file_path:
#         return  # User cancelled
    
#     # Generate the PDF
#     try:
#         c = canvas.Canvas(file_path, pagesize=A4)
#         draw_resume(c, style, name, email, phone, summary, education, 
#                    skills, experience, languages, certificates, awards, interests)
#         c.save()
        
#         # Show success message
#         messagebox.showinfo("Success", f"Resume successfully saved to:\n{file_path}")
        
#         # Optionally open the PDF
#         if messagebox.askyesno("Open PDF", "Would you like to open the generated PDF?"):
#             webbrowser.open_new(file_path)
#     except Exception as e:
#         messagebox.showerror("Error", f"Failed to generate PDF:\n{str(e)}")

# def draw_resume(c, style, name, email, phone, summary, education, skills, 
#                experience, languages, certificates, awards, interests):
#     """Draw the resume using the selected template"""
#     width, height = A4
#     margin = 40
#     sidebar_width = width * style["sidebar_width"]
#     main_width = width - sidebar_width - margin
#     y_position = height - margin
#     page_number = 1
    
#     # Set up fonts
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
#         """Draw the sidebar with personal info and sections"""
#         c.setFillColor(style["sidebar_bg"])
#         c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
        
#         sidebar_x = margin / 2
#         sidebar_y = height - margin
        
#         # Profile photo
#         if profile_photo_path and os.path.exists(profile_photo_path):
#             try:
#                 photo_size = 80
#                 c.drawImage(profile_photo_path, 
#                           sidebar_x, 
#                           sidebar_y - photo_size - 10, 
#                           width=photo_size, 
#                           height=photo_size,
#                           mask='auto')
#                 sidebar_y -= photo_size + 20
#             except:
#                 pass
        
#         # Contact info
#         c.setFont(f"{font_name}-Bold", header_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_x, sidebar_y, "CONTACT")
#         sidebar_y -= header_size + 5
        
#         c.setFont(font_name, body_size)
#         c.setFillColor(style["text"])
        
#         for line in wrap_text(email, 25):
#             c.drawString(sidebar_x, sidebar_y, line)
#             sidebar_y -= body_size + 2
        
#         for line in wrap_text(phone, 25):
#             c.drawString(sidebar_x, sidebar_y, line)
#             sidebar_y -= body_size + 2
        
#         sidebar_y -= 10
        
#         # Draw sidebar sections
#         def draw_sidebar_section(title, content):
#             nonlocal sidebar_y
#             check_page_break(50)  # Estimate space needed
            
#             c.setFont(f"{font_name}-Bold", header_size)
#             c.setFillColor(style["primary"])
#             c.drawString(sidebar_x, sidebar_y, title.upper())
#             sidebar_y -= header_size + 5
            
#             c.setFont(font_name, body_size)
#             c.setFillColor(style["text"])
            
#             for line in wrap_text(content, 25):
#                 if sidebar_y < margin:
#                     check_page_break(body_size + 5)
#                 c.drawString(sidebar_x + 5, sidebar_y, f"{style['bullet']} {line}")
#                 sidebar_y -= body_size + 2
            
#             sidebar_y -= 8
        
#         if skills:
#             draw_sidebar_section("Skills", skills)
#         if languages:
#             draw_sidebar_section("Languages", languages)
#         if certificates:
#             draw_sidebar_section("Certifications", certificates)
#         if interests:
#             draw_sidebar_section("Interests", interests)
    
#     def draw_header():
#         """Draw the main header with name and title"""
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
#         """Draw page footer"""
#         c.setFont(font_name, small_size)
#         c.setFillColor(style["secondary"])
#         footer_text = f"Page {page_number}"
#         text_width = c.stringWidth(footer_text, font_name, small_size)
#         c.drawString((width - text_width) / 2, 20, footer_text)
    
#     def draw_section(title, content):
#         """Draw a content section"""
#         nonlocal y_position
        
#         required_space = header_size + style["section_spacing"] + \
#                        (len(wrap_text(content, 70)) * (body_size + 2))
#         check_page_break(required_space)
        
#         c.setFont(f"{font_name}-Bold", header_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_width + margin, y_position, title.upper())
#         y_position -= header_size + 5
        
#         c.setFont(font_name, body_size)
#         c.setFillColor(style["text"])
        
#         for line in wrap_text(content, 70):
#             check_page_break(body_size + 2)
#             c.drawString(sidebar_width + margin + 5, y_position, line)
#             y_position -= body_size + 2
        
#         y_position -= style["section_spacing"]
    
#     # Start drawing the resume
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
    
#     draw_footer()

# # Create the main GUI window
# root = tk.Tk()
# root.title("Professional Resume Builder")
# root.geometry("800x900")

# # Configure grid weights
# root.grid_columnconfigure(0, weight=1)
# root.grid_columnconfigure(1, weight=3)
# root.grid_rowconfigure(0, weight=0)
# for i in range(1, 12):
#     root.grid_rowconfigure(i, weight=1)

# # Top control panel
# control_frame = tk.Frame(root, padx=10, pady=10)
# control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

# tk.Button(control_frame, text="Upload Photo", command=upload_photo,
#          bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)

# tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)
# template_choice = tk.StringVar(value="Professional Blue")
# template_menu = tk.OptionMenu(control_frame, template_choice, *TEMPLATES.keys())
# template_menu.pack(side=tk.LEFT, padx=5)

# generate_btn = tk.Button(control_frame, text="Generate PDF Resume", 
#                         command=generate_pdf_resume, bg="#27AE60", fg="white",
#                         padx=20, pady=5)
# generate_btn.pack(side=tk.RIGHT, padx=5)

# # Create form fields
# labels = [
#     "Full Name*", "Email*", "Phone*", 
#     "Profile Summary", "Education", "Skills", 
#     "Work Experience", "Languages", "Certifications", 
#     "Awards & Honors", "Interests"
# ]

# entries = []
# for i, label_text in enumerate(labels):
#     # Create label
#     label = tk.Label(root, text=label_text, anchor="e")
#     label.grid(row=i+1, column=0, sticky="nsew", padx=10, pady=5)
    
#     # Create input field
#     if label_text.endswith("*"):  # Required fields
#         entry = tk.Entry(root, width=50)
#         entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
#     else:
#         entry = tk.Text(root, height=4, width=50, wrap=tk.WORD)
#         entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
    
#     entries.append(entry)

# # Unpack entries to named variables
# (entry_name, entry_email, entry_phone, text_summary, text_education,
#  text_skills, text_experience, text_languages, text_certificates,
#  text_awards, text_interests) = entries

# # Start the application
# root.mainloop()



# all fonts acceptable version

import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from textwrap import wrap
import os
import webbrowser

# === NEW: Font registration ===
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# Path to Windows fonts
FONTS_DIR = r"C:\Windows\Fonts"

# Map friendly font names to TTF files
FONT_MAP = {
    "Arial": "arial.ttf",
    "Arial-Bold": "arialbd.ttf",
    "Calibri": "calibri.ttf",
    "Calibri-Bold": "calibrib.ttf",
    "Times-Roman": "times.ttf",
    "Times-Bold": "timesbd.ttf",
    "Helvetica": None,  # built-in, no file needed
    "Helvetica-Bold": None
}

def register_all_fonts():
    for font_name, file_name in FONT_MAP.items():
        if file_name:  # needs registration
            font_path = os.path.join(FONTS_DIR, file_name)
            if os.path.exists(font_path):
                try:
                    pdfmetrics.registerFont(TTFont(font_name, font_path))
                    print(f"Registered font: {font_name}")
                except Exception as e:
                    print(f"Failed to register {font_name}: {e}")
            else:
                print(f"Font file not found for: {font_name}, using fallback.")
    print("Font registration complete.")

# Call at startup
register_all_fonts()

# === Global variable for profile photo ===
profile_photo_path = None

# === Templates ===
TEMPLATES = {
    "Professional Blue": {
        "primary": colors.HexColor("#2C3E50"),
        "secondary": colors.HexColor("#3498DB"),
        "accent": colors.HexColor("#E74C3C"),
        "text": colors.black,
        "sidebar_bg": colors.HexColor("#F5F5F5"),
        "bullet": "•",
        "sidebar_width": 0.28,
        "font_name": "Helvetica",
        "font_sizes": {"title": 18, "header": 12, "body": 10, "small": 8},
        "line_spacing": 1.2,
        "section_spacing": 15,
        "ats_optimized": True
    },
    "Modern Green": {
        "primary": colors.HexColor("#27AE60"),
        "secondary": colors.HexColor("#2ECC71"),
        "accent": colors.HexColor("#E67E22"),
        "text": colors.HexColor("#333333"),
        "sidebar_bg": colors.HexColor("#ECF0F1"),
        "bullet": "➤",
        "sidebar_width": 0.25,
        "font_name": "Calibri",
        "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9},
        "line_spacing": 1.15,
        "section_spacing": 12,
        "ats_optimized": True
    },
    "Classic Black": {
        "primary": colors.black,
        "secondary": colors.HexColor("#555555"),
        "accent": colors.HexColor("#777777"),
        "text": colors.black,
        "sidebar_bg": colors.white,
        "bullet": "▪",
        "sidebar_width": 0.3,
        "font_name": "Times-Roman",
        "font_sizes": {"title": 18, "header": 12, "body": 11, "small": 9},
        "line_spacing": 1.1,
        "section_spacing": 10,
        "ats_optimized": True
    },
    "Creative Teal": {
        "primary": colors.HexColor("#12A89D"),
        "secondary": colors.HexColor("#16C2B3"),
        "accent": colors.HexColor("#3B3B3B"),
        "text": colors.HexColor("#222222"),
        "sidebar_bg": colors.HexColor("#F8F9FA"),
        "bullet": "►",
        "sidebar_width": 0.22,
        "font_name": "Arial",
        "font_sizes": {"title": 20, "header": 13, "body": 11, "small": 9},
        "line_spacing": 1.25,
        "section_spacing": 14,
        "ats_optimized": True
    }
}

# === Functions ===
def upload_photo():
    global profile_photo_path
    profile_photo_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")],
        title="Select Profile Photo"
    )
    if profile_photo_path:
        messagebox.showinfo("Success", "Profile photo selected successfully!")

def wrap_text(text, width):
    lines = []
    for paragraph in text.split('\n'):
        if paragraph.strip():
            wrapped = wrap(paragraph.strip(), width)
            lines.extend(wrapped)
        lines.append("")
    return lines

def generate_pdf_resume():
    name = entry_name.get().strip()
    email = entry_email.get().strip()
    phone = entry_phone.get().strip()

    if not name or not email or not phone:
        messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
        return

    summary = text_summary.get("1.0", tk.END).strip()
    education = text_education.get("1.0", tk.END).strip()
    skills = text_skills.get("1.0", tk.END).strip()
    experience = text_experience.get("1.0", tk.END).strip()
    languages = text_languages.get("1.0", tk.END).strip()
    certificates = text_certificates.get("1.0", tk.END).strip()
    awards = text_awards.get("1.0", tk.END).strip()
    interests = text_interests.get("1.0", tk.END).strip()

    template_name = template_choice.get()
    style = TEMPLATES[template_name]

    # Fallback if font not found
    font_to_use = style["font_name"]
    if font_to_use not in pdfmetrics.getRegisteredFontNames() and font_to_use not in ("Helvetica", "Times-Roman", "Courier"):
        font_to_use = "Helvetica"
        style["font_name"] = "Helvetica"

    default_filename = f"{name.replace('_', ' ')}_{template_name}_Resume.pdf"
    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF Files", "*.pdf")],
        initialfile=default_filename,
        title="Save Resume As"
    )

    if not file_path:
        return

    try:
        c = canvas.Canvas(file_path, pagesize=A4)
        draw_resume(c, style, name, email, phone, summary, education, 
                    skills, experience, languages, certificates, awards, interests)
        c.save()
        messagebox.showinfo("Success", f"Resume saved to:\n{file_path}")
        if messagebox.askyesno("Open PDF", "Would you like to open it?"):
            webbrowser.open_new(file_path)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate PDF:\n{str(e)}")

def draw_resume(c, style, name, email, phone, summary, education, skills, 
                experience, languages, certificates, awards, interests):

    width, height = A4
    margin = 40
    sidebar_width = width * style["sidebar_width"]
    y_position = height - margin
    page_number = 1

    font_name = style["font_name"]
    title_size = style["font_sizes"]["title"]
    header_size = style["font_sizes"]["header"]
    body_size = style["font_sizes"]["body"]
    small_size = style["font_sizes"]["small"]

    def check_page_break(required_space):
        nonlocal y_position, page_number
        if y_position < margin + required_space:
            draw_footer()
            c.showPage()
            page_number += 1
            y_position = height - margin
            draw_sidebar()
            draw_header()

    def draw_sidebar():
        c.setFillColor(style["sidebar_bg"])
        c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
        sidebar_x = margin / 2
        sidebar_y = height - margin

        if profile_photo_path and os.path.exists(profile_photo_path):
            try:
                photo_size = 80
                c.drawImage(profile_photo_path, 
                            sidebar_x, sidebar_y - photo_size - 10, 
                            width=photo_size, height=photo_size, mask='auto')
                sidebar_y -= photo_size + 20
            except:
                pass

        c.setFont(f"{font_name}-Bold", header_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_x, sidebar_y, "CONTACT")
        sidebar_y -= header_size + 5

        c.setFont(font_name, body_size)
        c.setFillColor(style["text"])
        for line in wrap_text(email, 25):
            c.drawString(sidebar_x, sidebar_y, line)
            sidebar_y -= body_size + 2
        for line in wrap_text(phone, 25):
            c.drawString(sidebar_x, sidebar_y, line)
            sidebar_y -= body_size + 2
        sidebar_y -= 10

        def draw_sidebar_section(title, content):
            nonlocal sidebar_y
            check_page_break(50)
            c.setFont(f"{font_name}-Bold", header_size)
            c.setFillColor(style["primary"])
            c.drawString(sidebar_x, sidebar_y, title.upper())
            sidebar_y -= header_size + 5
            c.setFont(font_name, body_size)
            c.setFillColor(style["text"])
            for line in wrap_text(content, 25):
                if sidebar_y < margin:
                    check_page_break(body_size + 5)
                c.drawString(sidebar_x + 5, sidebar_y, f"{style['bullet']} {line}")
                sidebar_y -= body_size + 2
            sidebar_y -= 8

        if skills:
            draw_sidebar_section("Skills", skills)
        if languages:
            draw_sidebar_section("Languages", languages)
        if certificates:
            draw_sidebar_section("Certifications", certificates)
        if interests:
            draw_sidebar_section("Interests", interests)

    def draw_header():
        nonlocal y_position
        c.setFont(f"{font_name}-Bold", title_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_width + margin, y_position, name.upper())
        y_position -= title_size + 5
        c.setFont(font_name, body_size)
        c.setFillColor(style["secondary"])
        c.drawString(sidebar_width + margin, y_position, email)
        y_position -= body_size + 2
        c.drawString(sidebar_width + margin, y_position, phone)
        y_position -= body_size + 15

    def draw_footer():
        c.setFont(font_name, small_size)
        c.setFillColor(style["secondary"])
        footer_text = f"Page {page_number}"
        text_width = c.stringWidth(footer_text, font_name, small_size)
        c.drawString((width - text_width) / 2, 20, footer_text)

    def draw_section(title, content):
        nonlocal y_position
        required_space = header_size + style["section_spacing"] + \
            (len(wrap_text(content, 70)) * (body_size + 2))
        check_page_break(required_space)
        c.setFont(f"{font_name}-Bold", header_size)
        c.setFillColor(style["primary"])
        c.drawString(sidebar_width + margin, y_position, title.upper())
        y_position -= header_size + 5
        c.setFont(font_name, body_size)
        c.setFillColor(style["text"])
        for line in wrap_text(content, 70):
            check_page_break(body_size + 2)
            c.drawString(sidebar_width + margin + 5, y_position, line)
            y_position -= body_size + 2
        y_position -= style["section_spacing"]

    draw_sidebar()
    draw_header()
    if summary:
        draw_section("Profile Summary", summary)
    if experience:
        draw_section("Work Experience", experience)
    if education:
        draw_section("Education", education)
    if awards:
        draw_section("Awards & Honors", awards)
    draw_footer()

# === GUI ===
root = tk.Tk()
root.title("Professional Resume Builder")
root.geometry("800x900")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=3)
root.grid_rowconfigure(0, weight=0)
for i in range(1, 12):
    root.grid_rowconfigure(i, weight=1)

control_frame = tk.Frame(root, padx=10, pady=10)
control_frame.grid(row=0, column=0, columnspan=2, sticky="ew")

tk.Button(control_frame, text="Upload Photo", command=upload_photo,
          bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)
template_choice = tk.StringVar(value="Professional Blue")
tk.OptionMenu(control_frame, template_choice, *TEMPLATES.keys()).pack(side=tk.LEFT, padx=5)
tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
          bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

labels = [
    "Full Name*", "Email*", "Phone*",
    "Profile Summary", "Education", "Skills",
    "Work Experience", "Languages", "Certifications",
    "Awards & Honors", "Interests"
]

entries = []
for i, label_text in enumerate(labels):
    tk.Label(root, text=label_text, anchor="e").grid(row=i+1, column=0, sticky="nsew", padx=10, pady=5)
    if label_text.endswith("*"):
        entry = tk.Entry(root, width=50)
        entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
    else:
        entry = tk.Text(root, height=4, width=50, wrap=tk.WORD)
        entry.grid(row=i+1, column=1, sticky="nsew", padx=10, pady=5)
    entries.append(entry)

(entry_name, entry_email, entry_phone, text_summary, text_education,
 text_skills, text_experience, text_languages, text_certificates,
 text_awards, text_interests) = entries

root.mainloop()
