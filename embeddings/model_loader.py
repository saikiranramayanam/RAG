from sentence_transformers import SentenceTransformer
from PIL import Image

class EmbeddingModel:

    def __init__(self):
        print("Loading CLIP embedding model...")
        self.model = SentenceTransformer("clip-ViT-B-32")

    def embed_text(self, text):
        embedding = self.model.encode(text)
        return embedding

    def embed_image(self, image_path):
        image = Image.open(image_path)
        embedding = self.model.encode(image)
        return embedding