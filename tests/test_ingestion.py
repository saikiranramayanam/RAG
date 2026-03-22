from ingestion.document_parser import parse_pdf, parse_text_file
from ingestion.image_processor import process_standalone_image

pdf_data = parse_pdf("sample_documents/report.pdf")

print("\nTEXT CHUNKS")
print(pdf_data["text_chunks"][:2])

print("\nIMAGES")
print(pdf_data["images"])

text_data = parse_text_file("sample_documents/notes.txt")
print("\nTEXT FILE")
print(text_data)

image_data = process_standalone_image("sample_documents/chart.png")
print("\nIMAGE OCR")
print(image_data)