from app.document_processor import extract_text_from_docx

file_path = "backend/uploads/Employment Agreement.docx"

text = extract_text_from_docx(file_path)

print("Extracted DOCX Text:")
print(text)