# lastone_multi_entries.py

import tkinter as tk
from tkinter import messagebox, filedialog
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
import webbrowser
import re
import tempfile
import fitz  # PyMuPDF (for PDF → PNG conversion)
from PIL import Image, ImageTk

# ===== Fonts Setup =====
FONTS_DIR = r"C:\Windows\Fonts"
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

# ===== Helper functions =====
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

EMAIL_REGEX = r'^[\w\.-]+@[\w\.-]+\.\w+$'
def is_valid_email(email):
    return re.match(EMAIL_REGEX, email) is not None
def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

# ===== Data Collector (supports multi-entry fields) =====
def collect_form_data():
    data = {}
    for i, label in enumerate(labels):
        widget = entries[i]
        if isinstance(widget, list):  # multiple entries
            values = []
            for w in widget:
                if isinstance(w, tk.Entry):
                    val = w.get().strip()
                else:
                    val = w.get("1.0", tk.END).strip()
                if val:
                    values.append(val)
            data[label] = "\n\n".join(values)  # blank line between entries
        elif isinstance(widget, tk.Entry):
            data[label] = widget.get().strip()
        else:
            data[label] = widget.get("1.0", tk.END).strip()
    return data

# ===== PDF generator =====
def generate_pdf_resume():
    choice = template_choice.get()
    style = TEMPLATES[choice]
    data = collect_form_data()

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

# ===== PNG generator =====
def generate_png_resume():
    choice = template_choice.get()
    style = TEMPLATES[choice]
    data = collect_form_data()

    if not data["Full Name*"] or not data["Email*"] or not data["Phone*"]:
        messagebox.showerror("Error", "Name, Email, and Phone are required fields!")
        return
    if not is_valid_email(data["Email*"]):
        messagebox.showerror("Invalid Email", "Please enter a valid email address.")
        return
    if not is_valid_phone(data["Phone*"]):
        messagebox.showerror("Invalid Phone", "Please enter a valid 10-digit phone number.")
        return

    file_path = filedialog.asksaveasfilename(defaultextension=".png",
        filetypes=[("PNG Files", "*.png")],
        initialfile=f"{data['Full Name*']}_{choice}_Resume.png")
    if not file_path:
        return

    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
            c = canvas.Canvas(tmp_pdf.name, pagesize=A4)
            draw_resume(c, style, data)
            c.save()

            pdf_doc = fitz.open(tmp_pdf.name)
            page = pdf_doc[0]
            pix = page.get_pixmap(dpi=200)
            pix.save(file_path)

        messagebox.showinfo("Success", f"Resume saved as PNG:\n{file_path}")
        if messagebox.askyesno("Open PNG", "Would you like to open it?"):
            webbrowser.open_new(file_path)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to generate PNG:\n{e}")

# ===== Draw Resume =====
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
            c.drawImage(profile_photo_path, sx, sy - photo_size,
                        width=photo_size, height=photo_size, mask="auto")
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

# ===== Refresh functions =====
def refresh_text_fields():
    for widget in entries:
        if isinstance(widget, list):
            for w in widget:
                if isinstance(w, tk.Entry):
                    w.delete(0, tk.END)
                else:
                    w.delete("1.0", tk.END)
        elif isinstance(widget, tk.Entry):
            widget.delete(0, tk.END)
        else:
            widget.delete("1.0", tk.END)
    messagebox.showinfo("Resume Builder", "✅ All text fields have been cleared!")

def refresh_photo():
    global profile_photo_path
    profile_photo_path = None
    messagebox.showinfo("Resume Builder", "✅ Profile photo has been cleared!")

# ===== Template Preview Selector (unchanged) =====
def load_template_previews(preview_frame):
    global template_choice, preview_images, preview_frames
    preview_images = {}
    preview_frames = {}

    def select_template(name):
        template_choice.set(name)
        for frame in preview_frames.values():
            frame.config(bd=2, relief="ridge", bg="SystemButtonFace")
        preview_frames[name].config(bd=4, relief="solid", bg="#3498DB")

    for i, name in enumerate(TEMPLATES.keys()):
        preview_path = os.path.join("previews", f"{name}.png")
        if not os.path.exists(preview_path):
            continue
        img = Image.open(preview_path)
        img.thumbnail((160, 300))
        tk_img = ImageTk.PhotoImage(img)
        preview_images[name] = tk_img

        frame = tk.Frame(preview_frame, bd=2, relief="ridge", padx=5, pady=5)
        frame.grid(row=i // 10, column=i % 10, padx=20, pady=20)
        preview_frames[name] = frame

        lbl = tk.Label(frame, image=tk_img, cursor="hand2")
        lbl.pack()
        lbl.bind("<Button-1>", lambda e, n=name: select_template(n))
        tk.Label(frame, text=name, wraplength=160).pack(pady=5)

    default_name = template_choice.get() if template_choice.get() in TEMPLATES else list(TEMPLATES.keys())[0]
    template_choice.set(default_name)
    if default_name in preview_frames:
        preview_frames[default_name].config(bd=4, relief="solid", bg="#3498DB")

# ===== GUI Setup =====
root = tk.Tk()
root.title("Resume Builder")
root.geometry("1000x1000")

# Main canvas for scrolling
main_canvas = tk.Canvas(root, bg="white")
main_scrollbar = tk.Scrollbar(root, orient="vertical", command=main_canvas.yview)
main_canvas.configure(yscrollcommand=main_scrollbar.set)
main_scrollbar.pack(side="right", fill="y")
main_canvas.pack(side="left", fill="both", expand=True)

main_frame = tk.Frame(main_canvas, bg="white")
main_window = main_canvas.create_window((0, 0), window=main_frame, anchor="nw")
main_frame.bind("<Configure>", lambda e: main_canvas.configure(scrollregion=main_canvas.bbox("all")))

def on_mousewheel(event):
    main_canvas.yview_scroll(-1 * (event.delta // 120), "units")
main_canvas.bind_all("<MouseWheel>", on_mousewheel)

# Control Buttons
control_frame = tk.Frame(main_frame, padx=10, pady=10, bg="white")
control_frame.pack(fill="x", pady=5)
btn_style = {"padx": 15, "pady": 5, "fg": "white", "font": ("Arial", 10, "bold")}
tk.Button(control_frame, text="Upload Photo", command=upload_photo,
          bg="#3498DB", **btn_style).pack(side=tk.LEFT, padx=5)
tk.Button(control_frame, text="Refresh Text Fields", command=refresh_text_fields,
          bg="#E67E22", **btn_style).pack(side=tk.LEFT, padx=5)
tk.Button(control_frame, text="Refresh Photo", command=refresh_photo,
          bg="#C0392B", **btn_style).pack(side=tk.LEFT, padx=5)
tk.Button(control_frame, text="Generate PNG Resume", command=generate_png_resume,
          bg="#8E44AD", **btn_style).pack(side=tk.RIGHT, padx=5)
tk.Button(control_frame, text="Generate PDF Resume", command=generate_pdf_resume,
          bg="#27AE60", **btn_style).pack(side=tk.RIGHT, padx=5)

# Template Preview Section
tk.Label(main_frame, text="Choose Your Template:", 
         font=("Arial", 14, "bold"), bg="white").pack(pady=10)

preview_canvas = tk.Canvas(main_frame, height=300, bg="white", highlightthickness=0)
preview_scrollbar = tk.Scrollbar(main_frame, orient="horizontal", command=preview_canvas.xview)
preview_scrollbar.config(width=18)
preview_frame = tk.Frame(preview_canvas, bg="white")
preview_frame.bind("<Configure>", lambda e: preview_canvas.configure(scrollregion=preview_canvas.bbox("all")))
preview_canvas.create_window((0, 0), window=preview_frame, anchor="nw")
preview_canvas.configure(xscrollcommand=preview_scrollbar.set)
preview_canvas.pack(fill="x", expand=False, pady=(0, 15))
preview_scrollbar.pack(fill="x", pady=(0, 20))

template_choice = tk.StringVar(value="Professional Blue")
load_template_previews(preview_frame)

# ===== Resume Form Section =====
form_frame = tk.Frame(main_frame, padx=20, pady=20, bg="white")
form_frame.pack(fill="both", expand=True)

labels = [
    "Full Name*", "Email*", "Phone*", "Profile Summary",
    "Education", "Skills", "Work Experience",
    "Languages", "Certifications", "Interests"
]
entries = []

def add_entry(container, entries_list, is_text=False):
    if is_text:
        entry = tk.Text(container, height=3, width=60, wrap=tk.WORD, font=("Arial", 10))
    else:
        entry = tk.Entry(container, width=60, font=("Arial", 10))
    entry.pack(fill="x", pady=5)  # space between entries
    entries_list.append(entry)

multi_entry_sections = ["Education", "Skills", "Work Experience", "Languages", "Certifications"]

for i, label_text in enumerate(labels):
    tk.Label(form_frame, text=label_text, anchor="w",
             font=("Arial", 10, "bold"), bg="white").grid(row=i, column=0, sticky="w", padx=10, pady=5)

    # required single-line fields
    if label_text.endswith("*"):
        entry = tk.Entry(form_frame, width=60, font=("Arial", 10))
        entry.grid(row=i, column=1, sticky="ew", padx=10, pady=5)
        entries.append(entry)

    # multi-entry sections with +Add button
    elif label_text in multi_entry_sections:
        frame = tk.Frame(form_frame, bg="white")
        frame.grid(row=i, column=1, sticky="ew", padx=10, pady=5)

        entries_list = []
        add_entry(frame, entries_list)  # start with one empty entry

        tk.Button(
            frame, text="+ Add", bg="#bdc3c7",
            command=lambda f=frame, e=entries_list: add_entry(f, e)
        ).pack(pady=5)

        entries.append(entries_list)

    # other multi-line text areas (summary, interests)
    else:
        entry = tk.Text(form_frame, height=4, width=60, wrap=tk.WORD, font=("Arial", 10))
        entry.grid(row=i, column=1, sticky="ew", padx=10, pady=5)
        entries.append(entry)

form_frame.grid_columnconfigure(1, weight=1)

root.mainloop()
