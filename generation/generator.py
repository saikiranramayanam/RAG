from transformers import LlavaProcessor, LlavaForConditionalGeneration
from PIL import Image
import torch
from dotenv import load_dotenv
import os

load_dotenv()

class Generator:

    def __init__(self):

        print("Loading LLaVA model...")

        self.processor = LlavaProcessor.from_pretrained(
            "llava-hf/llava-1.5-7b-hf"
        )

        self.model = LlavaForConditionalGeneration.from_pretrained(
            "llava-hf/llava-1.5-7b-hf",
            torch_dtype=torch.float16,
            device_map="auto"
        )

    def generate_answer(self, query, retrieved_items):

        text_context = []
        image_path = None

        for item in retrieved_items:

            if item["type"] == "text":
                text_context.append(item["content"])

            if item["type"] == "image" and image_path is None:
                image_path = item["content"]

        context = "\n".join(text_context)

        prompt = f"""
Use the provided context to answer the question.

Context:
{context}

Question:
{query}
"""

        if image_path:

            image = Image.open(image_path)

            inputs = self.processor(
                text=prompt,
                images=image,
                return_tensors="pt"
            ).to(self.model.device)

        else:

            inputs = self.processor(
                text=prompt,
                return_tensors="pt"
            ).to(self.model.device)

        output = self.model.generate(
            **inputs,
            max_new_tokens=200
        )

        answer = self.processor.decode(output[0], skip_special_tokens=True)

        return answer