import chromadb
from chromadb.config import Settings


class ChromaManager:

    def __init__(self):

        self.client = chromadb.Client(
            Settings(
                persist_directory="vector_db",
                anonymized_telemetry=False
            )
        )

        self.collection = self.client.get_or_create_collection(
            name="multimodal_docs"
        )
    def add_embeddings(self, embeddings):

        ids = []
        vectors = []
        metadatas = []
        documents = []

        for i, item in enumerate(embeddings):

            ids.append(str(i))

            vectors.append(item["embedding"].tolist())

            documents.append(str(item["content"]))

            metadatas.append({
                "type": item["type"],
                "page": item["page"]
            })

        self.collection.add(
            ids=ids,
            embeddings=vectors,
            documents=documents,
            metadatas=metadatas
        )
    def search(self, query_embedding, k=5):

        results = self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=k
        )

        return results