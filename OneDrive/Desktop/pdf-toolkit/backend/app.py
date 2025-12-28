from flask import Flask, request, send_file, jsonify
from pdf_utils import extract_pdf, merge_pdfs
from convert_utils import (
    pdf_to_images,
    docx_to_pdf,
    xlsx_to_pdf,
    images_to_pdf
)
import os
import zipfile

app = Flask(__name__)

UPLOAD = "uploads"
OUTPUT = "output"

os.makedirs(UPLOAD, exist_ok=True)
os.makedirs(OUTPUT, exist_ok=True)

# ---------- EXTRACT ----------
@app.route("/extract", methods=["POST"])
def extract():
    pdf = request.files["pdf"]
    start = int(request.form["start"])
    end = int(request.form["end"])
    name = request.form["name"]

    in_path = os.path.join(UPLOAD, pdf.filename)
    out_path = os.path.join(OUTPUT, name + ".pdf")

    pdf.save(in_path)
    extract_pdf(start, end, in_path, out_path)

    return send_file(out_path, as_attachment=True)


# ---------- MERGE ----------
@app.route("/merge", methods=["POST"])
def merge():
    files = request.files.getlist("pdfs")
    name = request.form["name"]

    paths = []
    for f in files:
        p = os.path.join(UPLOAD, f.filename)
        f.save(p)
        paths.append(p)

    out_path = os.path.join(OUTPUT, name + ".pdf")
    merge_pdfs(paths, out_path)

    return send_file(out_path, as_attachment=True)


# ---------- CONVERT ----------
@app.route("/convert", methods=["POST"])
def convert():
    conversion = request.form["type"]

    # -------- PDF → Images --------
    if conversion == "pdf_to_img":
        file = request.files["file"]
        input_path = os.path.join(UPLOAD, file.filename)
        file.save(input_path)

        img_dir = os.path.join(OUTPUT, "images")
        os.makedirs(img_dir, exist_ok=True)

        images = pdf_to_images(input_path, img_dir)

        zip_path = os.path.join(OUTPUT, "images.zip")
        with zipfile.ZipFile(zip_path, "w") as z:
            for img in images:
                z.write(img, os.path.basename(img))

        return send_file(zip_path, as_attachment=True)

    # -------- DOCX → PDF --------
    if conversion == "docx_to_pdf":
        file = request.files["file"]
        input_path = os.path.join(UPLOAD, file.filename)
        output_path = os.path.join(OUTPUT, "converted.pdf")

        file.save(input_path)
        docx_to_pdf(input_path, output_path)
        return send_file(output_path, as_attachment=True)

    # -------- XLSX → PDF --------
    if conversion == "xlsx_to_pdf":
        file = request.files["file"]
        input_path = os.path.join(UPLOAD, file.filename)
        output_path = os.path.join(OUTPUT, "converted.pdf")

        file.save(input_path)
        xlsx_to_pdf(input_path, output_path)
        return send_file(output_path, as_attachment=True)

    # -------- IMAGE(S) → PDF --------
    if conversion == "img_to_pdf":
        files = request.files.getlist("file")
        image_paths = []

        for f in files:
            path = os.path.join(UPLOAD, f.filename)
            f.save(path)
            image_paths.append(path)

        output_path = os.path.join(OUTPUT, "converted.pdf")
        images_to_pdf(image_paths, output_path)

        return send_file(output_path, as_attachment=True)

    return {"error": "Invalid conversion"}


if __name__ == "__main__":
    app.run(debug=True)
