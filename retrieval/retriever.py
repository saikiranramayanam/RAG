from embeddings.model_loader import EmbeddingModel
from vector_store.chroma_manager import ChromaManager


class Retriever:

    def __init__(self):

        self.embedding_model = EmbeddingModel()
        self.db = ChromaManager()

    def retrieve(self, query, k=8):

        print("Embedding query...")

        query_vector = self.embedding_model.embed_text(query)

        print("Searching vector database...")

        results = self.db.search(query_vector, k)

        retrieved_items = []

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        for doc, meta in zip(documents, metadatas):

            retrieved_items.append({
                "content": doc,
                "type": meta["type"],
                "page": meta["page"]
            })

        return retrieved_items