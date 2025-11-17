# import tkinter as tk
# from tkinter import messagebox, filedialog
# from reportlab.pdfgen import canvas
# from reportlab.lib.pagesizes import A4
# from reportlab.lib import colors
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# import os
# import webbrowser
# import language_tool_python  # For grammar correction

# # Detect fonts folder (Windows)
# FONTS_DIR = r"C:\Windows\Fonts"

# # Font mapping to actual file names
# FONT_MAP = {
#     "Arial": "arial.ttf",
#     "Arial-Bold": "arialbd.ttf",
#     "Calibri": "calibri.ttf",
#     "Calibri-Bold": "calibrib.ttf",
#     "Times-Roman": "times.ttf",
#     "Times-Bold": "timesbd.ttf",
#     "Cambria": "cambria.ttf",
#     "Cambria-Bold": "cambriab.ttf",
#     "Garamond": "garamond.ttf",
#     "Garamond-Bold": "garamond-bold.ttf",
#     "Georgia": "georgia.ttf",
#     "Georgia-Bold": "georgiab.ttf",
#     "Tahoma": "tahoma.ttf",
#     "Tahoma-Bold": "tahomabd.ttf",
#     "Verdana": "verdana.ttf",
#     "Verdana-Bold": "verdanab.ttf",
#     "TrebuchetMS": "trebuc.ttf",
#     "TrebuchetMS-Bold": "trebucbd.ttf"
# }

# def register_all_fonts():
#     for font_name, file_name in FONT_MAP.items():
#         font_path = os.path.join(FONTS_DIR, file_name)
#         if not os.path.exists(font_path):
#             continue
#         try:
#             pdfmetrics.registerFont(TTFont(font_name, font_path))
#         except Exception as e:
#             print(f"Failed to register {font_name}: {e}")

# register_all_fonts()

# profile_photo_path = None

# # Templates
# TEMPLATES = {
#     "Professional Blue": {
#         "primary": colors.HexColor("#2C3E50"),
#         "secondary": colors.HexColor("#3498DB"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#F5F5F5"),
#         "sidebar_width": 0.25,
#         "font_name": "Calibri",
#         "font_name_bold": "Calibri-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Modern Green": {
#         "primary": colors.HexColor("#27AE60"),
#         "secondary": colors.HexColor("#2ECC71"),
#         "text": colors.HexColor("#333333"),
#         "sidebar_bg": colors.HexColor("#ECF0F1"),
#         "sidebar_width": 0.25,
#         "font_name": "Calibri",
#         "font_name_bold": "Calibri-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 14, "paragraph": 5}
#     },
#     "Classic Black": {
#         "primary": colors.black,
#         "secondary": colors.HexColor("#555555"),
#         "text": colors.black,
#         "sidebar_bg": colors.white,
#         "sidebar_width": 0.3,
#         "font_name": "Times-Roman",
#         "font_name_bold": "Times-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 10, "paragraph": 3}
#     },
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
#     },
#     # New Templates
#     "Elegant Cambria": {
#         "primary": colors.HexColor("#1A1A1A"),
#         "secondary": colors.HexColor("#666666"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#FAFAFA"),
#         "sidebar_width": 0.26,
#         "font_name": "Cambria",
#         "font_name_bold": "Cambria-Bold",
#         "font_sizes": {"title": 19, "header": 13, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Refined Garamond": {
#         "primary": colors.HexColor("#2E2E2E"),
#         "secondary": colors.HexColor("#4F4F4F"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#FDFDFD"),
#         "sidebar_width": 0.25,
#         "font_name": "Garamond",
#         "font_name_bold": "Garamond-Bold",
#         "font_sizes": {"title": 20, "header": 13, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Professional Georgia": {
#         "primary": colors.HexColor("#1F1F1F"),
#         "secondary": colors.HexColor("#3D3D3D"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#FFFFFF"),
#         "sidebar_width": 0.27,
#         "font_name": "Georgia",
#         "font_name_bold": "Georgia-Bold",
#         "font_sizes": {"title": 19, "header": 13, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Corporate Tahoma": {
#         "primary": colors.HexColor("#202020"),
#         "secondary": colors.HexColor("#585858"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#F7F7F7"),
#         "sidebar_width": 0.25,
#         "font_name": "Tahoma",
#         "font_name_bold": "Tahoma-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Minimal Verdana": {
#         "primary": colors.HexColor("#181818"),
#         "secondary": colors.HexColor("#4A4A4A"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#FBFBFB"),
#         "sidebar_width": 0.25,
#         "font_name": "Verdana",
#         "font_name_bold": "Verdana-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
#     },
#     "Sleek Trebuchet": {
#         "primary": colors.HexColor("#202020"),
#         "secondary": colors.HexColor("#5C5C5C"),
#         "text": colors.black,
#         "sidebar_bg": colors.HexColor("#FDFDFD"),
#         "sidebar_width": 0.25,
#         "font_name": "TrebuchetMS",
#         "font_name_bold": "TrebuchetMS-Bold",
#         "font_sizes": {"title": 18, "header": 12, "body": 11},
#         "spacing": {"section": 12, "paragraph": 4}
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
#     c.setFont(font_name, font_size)
#     lines = []
#     for paragraph in text.split("\n"):
#         if not paragraph.strip():
#             lines.append("")
#             continue
#         words = paragraph.split(" ")
#         line = ""
#         for word in words:
#             if c.stringWidth((line + " " + word).strip(), font_name, font_size) <= max_width:
#                 line = (line + " " + word).strip()
#             else:
#                 if not line:
#                     while c.stringWidth(word, font_name, font_size) > max_width and font_size > 6:
#                         font_size -= 1
#                         c.setFont(font_name, font_size)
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
#     choice = template_choice.get()
#     if choice == "All Templates":
#         file_dir = filedialog.askdirectory(title="Select Folder to Save All Templates")
#         if not file_dir:
#             return
#         data = {label: entries[i].get().strip() if isinstance(entries[i], tk.Entry)
#                 else entries[i].get("1.0", tk.END).strip()
#                 for i, label in enumerate(labels)}
#         for name, style in TEMPLATES.items():
#             file_path = os.path.join(file_dir, f"{data['Full Name*']}_{name}_Resume.pdf")
#             try:
#                 c = canvas.Canvas(file_path, pagesize=A4)
#                 draw_resume(c, style, data)
#                 c.save()
#             except Exception as e:
#                 messagebox.showerror("Error", f"Failed for {name}: {e}")
#         messagebox.showinfo("Success", "All templates generated successfully!")
#         return

#     style = TEMPLATES[choice]
#     data = {label: entries[i].get().strip() if isinstance(entries[i], tk.Entry)
#             else entries[i].get("1.0", tk.END).strip()
#             for i, label in enumerate(labels)}

#     if not data["Full Name*"] or not data["Email*"] or not data["Phone*"]:
#         messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
#         return

#     file_path = filedialog.asksaveasfilename(
#         defaultextension=".pdf",
#         filetypes=[("PDF Files", "*.pdf")],
#         initialfile=f"{data['Full Name*']}_{choice}_Resume.pdf"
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

#     font_name = style["font_name"]
#     font_name_bold = style["font_name_bold"]

#     if font_name not in pdfmetrics.getRegisteredFontNames():
#         font_name = "Helvetica"
#     if font_name_bold not in pdfmetrics.getRegisteredFontNames():
#         font_name_bold = "Helvetica-Bold"

#     title_size = style["font_sizes"]["title"]
#     header_size = style["font_sizes"]["header"]
#     body_size = style["font_sizes"]["body"]

#     section_gap = style["spacing"]["section"]
#     paragraph_gap = style["spacing"]["paragraph"]

#     # >>> Alignment anchor used by BOTH columns <<<
#     main_start_y = height - margin - 30

#     def draw_sidebar():
#         c.setFillColor(style["sidebar_bg"])
#         c.rect(0, 0, sidebar_width, height, fill=True, stroke=False)
#         sx = margin / 2

#         if profile_photo_path and os.path.exists(profile_photo_path):
#             sy = height - margin
#             photo_size = 80
#             c.drawImage(profile_photo_path, sx, sy - photo_size, width=photo_size, height=photo_size, mask="auto")
#             sy -= photo_size + section_gap
#         else:
#             # No photo → align the first sidebar line with the main column start
#             sy = main_start_y

#         for section in ["Email*", "Phone*", "Skills", "Languages", "Certifications"]:
#             if data.get(section):
#                 c.setFont(font_name_bold, header_size)
#                 c.setFillColor(style["primary"])
#                 c.drawString(sx, sy, section.replace("*", "").upper())
#                 sy -= header_size + paragraph_gap
#                 if not section.startswith("Email") and not section.startswith("Phone"):
#                     sy -= body_size
#                 c.setFont(font_name, body_size)
#                 c.setFillColor(style["text"])
#                 lines = wrap_text_dynamic(c, data[section], font_name, body_size, sidebar_width - sx - 5)
#                 for line in lines:
#                     c.drawString(sx, sy, line)
#                     sy -= body_size + paragraph_gap
#                 sy -= section_gap

#     def draw_main():
#         y_position = main_start_y
#         c.setFont(font_name_bold, title_size)
#         c.setFillColor(style["primary"])
#         c.drawString(sidebar_width + margin, y_position, data["Full Name*"].upper())
#         y_position -= title_size + (section_gap * 2)
#         for section in ["Profile Summary", "Work Experience", "Education", "Interests"]:
#             if data.get(section):
#                 c.setFont(font_name_bold, header_size)
#                 c.setFillColor(style["primary"])
#                 c.drawString(sidebar_width + margin, y_position, section.upper())
#                 y_position -= header_size + paragraph_gap
#                 y_position -= body_size
#                 c.setFont(font_name, body_size)
#                 c.setFillColor(style["text"])
#                 lines = wrap_text_dynamic(c, data[section], font_name, body_size, width - sidebar_width - 2 * margin)
#                 for line in lines:
#                     c.drawString(sidebar_width + margin, y_position, line)
#                     y_position -= body_size + paragraph_gap
#                 y_position -= section_gap * 1.5

#     draw_sidebar()
#     draw_main()

# # GUI
# root = tk.Tk()
# root.title("Professional Resume Builder")
# root.geometry("800x900")

# control_frame = tk.Frame(root, padx=10, pady=10)
# control_frame.pack(fill="x")

# tk.Button(control_frame, text="Upload Photo", command=upload_photo,
#           bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
# tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)

# template_choice = tk.StringVar(value="Professional Blue")
# template_options = list(TEMPLATES.keys()) + ["All Templates"]
# tk.OptionMenu(control_frame, template_choice, *template_options).pack(side=tk.LEFT, padx=5)

# tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
#           bg="#27AE60", fg="white", padx=20, pady=5).pack(side=tk.RIGHT, padx=5)

# form_canvas = tk.Canvas(root)
# scrollbar = tk.Scrollbar(root, orient="vertical", command=form_canvas.yview)
# scrollable_frame = tk.Frame(form_canvas)

# scrollable_frame.bind(
#     "<Configure>",
#     lambda e: form_canvas.configure(scrollregion=form_canvas.bbox("all"))
# )

# form_window = form_canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
# form_canvas.configure(yscrollcommand=scrollbar.set)

# labels = ["Full Name*", "Email*", "Phone*", "Profile Summary", "Education", "Skills",
#           "Work Experience", "Languages", "Certifications", "Interests"]

# entries = []
# for i, label_text in enumerate(labels):
#     tk.Label(scrollable_frame, text=label_text, anchor="e").grid(row=i, column=0, sticky="nsew", padx=10, pady=5)
#     if label_text.endswith("*"):
#         entry = tk.Entry(scrollable_frame, width=50)
#     else:
#         entry = tk.Text(scrollable_frame, height=4, width=50, wrap=tk.WORD)
#     entry.grid(row=i, column=1, sticky="nsew", padx=10, pady=5)
#     entries.append(entry)

# form_canvas.pack(side="left", fill="both", expand=True)
# scrollbar.pack(side="right", fill="y")

# # ===== Grammar & Capitalization Feature with 1-second delay =====
# tool = language_tool_python.LanguageTool('en-US')
# typing_timers = {}

# def schedule_correction(widget):
#     widget_index = entries.index(widget)
#     if widget_index in typing_timers:
#         root.after_cancel(typing_timers[widget_index])
#     typing_timers[widget_index] = root.after(1000, lambda: auto_correct_text(widget))

# def auto_correct_text(widget):
#     try:
#         widget_index = entries.index(widget)
#         if labels[widget_index] in ["Full Name*", "Email*"]:
#             return

#         if isinstance(widget, tk.Entry):
#             text = widget.get()
#         else:
#             text = widget.get("1.0", tk.END).strip()

#         matches = tool.check(text)
#         corrected = language_tool_python.utils.correct(text, matches)

#         import re
#         corrected = re.sub(r'([.?,]\s+)([a-z])', lambda m: m.group(1) + m.group(2).upper(), corrected)

#         if corrected != text:
#             if isinstance(widget, tk.Entry):
#                 widget.delete(0, tk.END)
#                 widget.insert(0, corrected)
#             else:
#                 widget.delete("1.0", tk.END)
#                 widget.insert("1.0", corrected)

#     except Exception as e:
#         print("Correction error:", e)

# for i, widget in enumerate(entries):
#     if labels[i] not in ["Full Name*", "Email*"]:
#         widget.bind("<KeyRelease>", lambda e, w=widget: schedule_correction(w))

# root.mainloop()


###  this the final part with email validation mobile no validation  ###




import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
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
                    line = word
                    lines.append(line)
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

def generate_pdf_resume():
    choice = template_choice.get()
    style = TEMPLATES[choice] if choice != "All Templates" else None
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
    file_path = filedialog.asksaveasfilename(defaultextension=".pdf",
                                             filetypes=[("PDF Files", "*.pdf")],
                                             initialfile=f"{data['Full Name*']}_{choice}_Resume.pdf")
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

icon = tk.PhotoImage(file="icon.png")
root.iconphoto(True, icon)

control_frame = tk.Frame(root, padx=10, pady=10)
control_frame.pack(fill="x")

tk.Button(control_frame, text="Upload Photo", command=upload_photo,
          bg="#3498DB", fg="white", padx=10).pack(side=tk.LEFT, padx=5)
tk.Label(control_frame, text="Template:").pack(side=tk.LEFT, padx=5)

template_choice = tk.StringVar(value="Professional Blue")
template_options = list(TEMPLATES.keys())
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
