import pytesseract
from PIL import Image
import os

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


def process_image(image_path):

    with Image.open(image_path) as image:
        extracted_text = pytesseract.image_to_string(image)

    return {
        "type": "image",
        "image_path": image_path,
        "ocr_text": extracted_text
    }


def process_standalone_image(image_path):

    data = process_image(image_path)

    data["page"] = None

    return data