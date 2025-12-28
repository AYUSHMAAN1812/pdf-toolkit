from PyPDF2 import PdfReader, PdfWriter, PdfMerger

def extract_pdf(start, end, input_pdf, output_pdf):
    reader = PdfReader(input_pdf)
    writer = PdfWriter()

    for i in range(start - 1, end):
        writer.add_page(reader.pages[i])

    with open(output_pdf, "wb") as f:
        writer.write(f)


def merge_pdfs(pdf_paths, output_pdf):
    merger = PdfMerger()
    for path in pdf_paths:
        merger.append(path)
    merger.write(output_pdf)
    merger.close()
