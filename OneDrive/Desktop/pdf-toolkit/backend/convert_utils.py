from pdf2image import convert_from_path
from docx import Document
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
import openpyxl
from PIL import Image
import os

# ---------- PDF → IMAGES ----------
def pdf_to_images(pdf_path, output_dir):
    images = convert_from_path(pdf_path)
    paths = []

    for i, img in enumerate(images):
        path = os.path.join(output_dir, f"page_{i+1}.png")
        img.save(path, "PNG")
        paths.append(path)

    return paths


# ---------- DOCX → PDF ----------
def docx_to_pdf(docx_path, output_pdf):
    doc = Document(docx_path)
    c = canvas.Canvas(output_pdf, pagesize=A4)
    width, height = A4

    y = height - 40
    for para in doc.paragraphs:
        c.drawString(40, y, para.text)
        y -= 15
        if y < 40:
            c.showPage()
            y = height - 40

    c.save()


# ---------- XLSX → PDF ----------
def xlsx_to_pdf(xlsx_path, output_pdf):
    wb = openpyxl.load_workbook(xlsx_path)
    sheet = wb.active

    c = canvas.Canvas(output_pdf, pagesize=A4)
    width, height = A4

    x, y = 40, height - 40

    for row in sheet.iter_rows(values_only=True):
        line = " | ".join(str(cell) if cell else "" for cell in row)
        c.drawString(x, y, line)
        y -= 15

        if y < 40:
            c.showPage()
            y = height - 40

    c.save()


# ---------- IMAGE(S) → PDF ----------
def images_to_pdf(image_paths, output_pdf):
    images = []

    for img_path in image_paths:
        img = Image.open(img_path).convert("RGB")
        images.append(img)

    images[0].save(
        output_pdf,
        save_all=True,
        append_images=images[1:]
    )
