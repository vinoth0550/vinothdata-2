import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from textwrap import wrap
import os
import webbrowser

profile_photo_path = None


TEMPLATES = {
    "Advanced": {
        "primary": colors.HexColor("#2C3E50"),
        "secondary": colors.HexColor("#7F8C8D"),
        "bullet": "•",
        "sidebar_width_ratio": 0.3
    },
    "Modern": {
        "primary": colors.HexColor("#34495E"),
        "secondary": colors.HexColor("#BDC3C7"),
        "bullet": "➤",
        "sidebar_width_ratio": 0.25
    },
    "Classic": {
        "primary": colors.black,
        "secondary": colors.HexColor("#555555"),
        "bullet": "▪",
        "sidebar_width_ratio": 0.28
    },
    "semiClassic": {
        "primary": colors.HexColor("#12F5E9"),
        "secondary": colors.HexColor("#3B3B3B"),
        "bullet": "*",
        "sidebar_width_ratio": 0.28
    }
}


#  FUNCTIONS :

def upload_photo():
    global profile_photo_path
    profile_photo_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg")])
    if profile_photo_path:
        messagebox.showinfo("Photo Selected", f"Selected: {profile_photo_path}")

def wrap_text(text, width):
    lines = []
    for line in text.split('\n'):
        lines.extend(wrap(line.strip(), width))
    return lines

def generate_pdf_resume():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()

    if not name or not email or not phone:
        messagebox.showerror("Missing Info", "Name, Email, and Phone are required!")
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

    # Save As "path" defining :

    file_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("PDF files", "*.pdf")],
        initialfile=f"{name}{template_name}_Resume.pdf"
    )
    if not file_path:
        return

    c = canvas.Canvas(file_path, pagesize=A4)
    draw_resume(c, style, name, email, phone, summary, education, skills, experience, languages, certificates, awards, interests)
    c.save()

    messagebox.showinfo("Success", f"PDF resume saved as {file_path}!")
    try:
        webbrowser.open_new(file_path)
    except:
        pass

def draw_resume(c, style, name, email, phone, summary, education, skills, experience, languages, certificates, awards, interests):
    width, height = A4
    margin_bottom = 50
    sidebar_width = width * style["sidebar_width_ratio"]
    content_x = sidebar_width + 15
    y = height - 60
    page_number = 1

    def check_page_break(extra=60):
        nonlocal y, page_number
        if y < margin_bottom + extra:
            draw_footer(page_number)
            c.showPage()
            page_number += 1
            draw_sidebar()
            draw_header()

    def draw_sidebar():
        c.setFillColor(style["primary"])       
        c.rect(0, 0, sidebar_width, height, fill=1)

        if profile_photo_path:
            c.drawImage(profile_photo_path, 25, height - 120, width=80, height=80, mask='auto')

        sidebar_y = height - 140
        def sidebar_section(title, content):
            nonlocal sidebar_y
            c.setFont("Helvetica-Bold", 12)
            c.setFillColor(colors.white)
            c.drawString(20, sidebar_y, f"{style['bullet']} {title}")
            sidebar_y -= 18
            c.setFont("Helvetica", 10)
            for line in wrap_text(content, 28):
                c.drawString(30, sidebar_y, f"- {line}")
                sidebar_y -= 14
            sidebar_y -= 8

        sidebar_section("SKILLS", skills)
        sidebar_section("LANGUAGES", languages)
        sidebar_section("CERTIFICATES", certificates)
        # sidebar_section("HONORS & AWARDS", awards)                 [commanded this line]
        sidebar_section("INTERESTS", interests)

    def draw_header():
        nonlocal y
        y = height - 60
        c.setFont("Helvetica-Bold", 18)
        c.setFillColor(style["primary"])
        c.drawString(content_x, y, name)
        y -= 20
        c.setFont("Helvetica", 11)
        c.setFillColor(style["secondary"])  
        c.drawString(content_x, y, f"Email: {email} | Phone: {phone}")
        y -= 30

    def draw_footer(page_num):
        c.setFont("Helvetica", 9)
        c.setFillColor(style["secondary"])
        footer_text = f"Page {page_num}"
        text_width = c.stringWidth(footer_text, "Helvetica", 9)
        c.drawString((width - text_width) / 2, 20, footer_text)

    def draw_section(title, content):
        nonlocal y
        check_page_break()
        c.setFont("Helvetica-Bold", 12)
        c.setFillColor(style["primary"])
        c.drawString(content_x, y, f"{style['bullet']} {title}")
        y -= 15
        c.setFont("Helvetica", 10)
        c.setFillColor(colors.black)
        for line in wrap_text(content, 70):
            check_page_break()
            c.drawString(content_x + 10, y, line)
            y -= 12
        y -= 8

    draw_sidebar()
    draw_header()
    draw_section("PROFILE SUMMARY", summary)
    draw_section("WORK EXPERIENCE", experience)
    draw_section("EDUCATION", education)
    draw_footer(page_number)

# GUI

root = tk.Tk()
root.title("Resume Builder - PDF Export")

# Top Controls 
top_frame = tk.Frame(root)
top_frame.grid(row=0, column=0, columnspan=2, pady=10)

tk.Button(top_frame, text="Upload Photo", command=upload_photo).grid(row=0, column=0, padx=5)
template_choice = tk.StringVar()
template_choice.set("Advanced")
tk.Label(top_frame, text="Template").grid(row=0, column=1, padx=5)
tk.OptionMenu(top_frame, template_choice, *TEMPLATES.keys()).grid(row=0, column=2, padx=5)
tk.Button(top_frame, text="Generate PDF Resume", command=generate_pdf_resume, bg="#27AE60", fg="white").grid(row=0, column=3, padx=5)

labels = ["Full Name", "Email", "Phone", "Profile Summary", "Education", "Skills", "Experience", "Languages", "Certificates", "Honor Awards", "Interests"]
entries = []

for i, label_text in enumerate(labels):
    tk.Label(root, text=label_text).grid(row=i+1, column=0, sticky="e", pady=3)
    if label_text in ["Full Name", "Email", "Phone"]:
        entry = tk.Entry(root, width=50)
    else:
        entry = tk.Text(root, height=4 if label_text != "Profile Summary" else 3, width=50, wrap=tk.WORD)
    entry.grid(row=i+1, column=1, padx=10, pady=3)
    entries.append(entry)

(entry_name, entry_email, entry_phone, text_summary, text_education,
 text_skills, text_experience, text_languages, text_certificates,
 text_awards, text_interests) = entries

root.mainloop()
