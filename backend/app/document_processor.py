from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(file_path):
    pdf_reader = PdfReader(file_path)
    extracted_text = ""

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text


def extract_text_from_docx(file_path):
    document = Document(file_path)
    extracted_text = ""

    for paragraph in document.paragraphs:
        if paragraph.text:
            extracted_text += paragraph.text + "\n"

    return extracted_text