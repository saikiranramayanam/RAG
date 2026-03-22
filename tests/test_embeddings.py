from ingestion.document_parser import parse_pdf
from embeddings.embedder import MultimodalEmbedder

pdf_data = parse_pdf("sample_documents/report.pdf")

embedder = MultimodalEmbedder()

embeddings = embedder.embed_documents(pdf_data)

print("\nTOTAL EMBEDDINGS:", len(embeddings))

print("\nFIRST EMBEDDING SAMPLE:")
print(embeddings[0])