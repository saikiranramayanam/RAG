from embeddings.model_loader import EmbeddingModel

class MultimodalEmbedder:

    def __init__(self):
        self.model = EmbeddingModel()

    def embed_documents(self, parsed_data):

        embeddings = []

        # Process text
        for chunk in parsed_data["text_chunks"]:

            vector = self.model.embed_text(chunk["text"])

            embeddings.append({
                "embedding": vector,
                "content": chunk["text"],
                "type": "text",
                "page": chunk["page"]
            })

        # Process images
        for img in parsed_data["images"]:

            image_vector = self.model.embed_image(img["image_path"])

            ocr_vector = self.model.embed_text(img["ocr_text"])

             # Combine embeddings
            vector = (image_vector + ocr_vector) / 2

            embeddings.append({
                "embedding": vector,
                "content": img["image_path"],
                "type": "image",
                "page": img["page"],
                "ocr_text": img["ocr_text"]
             })

        return embeddings