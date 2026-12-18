from app.document_processor import extract_text_from_pdf

file_path = "backend/uploads/Employment Agreement.pdf"

text = extract_text_from_pdf(file_path)

print("Extracted PDF Text:")
print(text)