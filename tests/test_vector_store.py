from ingestion.document_parser import parse_pdf
from embeddings.embedder import MultimodalEmbedder
from vector_store.chroma_manager import ChromaManager

print("Parsing document...")
data = parse_pdf("sample_documents/report.pdf")

print("Creating embeddings...")
embedder = MultimodalEmbedder()
embeddings = embedder.embed_documents(data)

print("Saving to vector database...")
db = ChromaManager()
db.add_embeddings(embeddings)

print("Database populated!")