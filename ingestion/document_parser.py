import fitz
import os
from ingestion.image_processor import process_image


def parse_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    results = {
        "text_chunks": [],
        "images": [],
        "tables": [],
        "metadata": {
            "document": os.path.basename(pdf_path)
        }
    }

    for page_number in range(len(doc)):

        page = doc.load_page(page_number)

        text = page.get_text()

        if text.strip():
            results["text_chunks"].append({
                "page": page_number + 1,
                "text": text
            })

        image_list = page.get_images(full=True)

        for img_index, img in enumerate(image_list):

            xref = img[0]
            base_image = doc.extract_image(xref)

            image_bytes = base_image["image"]
            image_ext = base_image["ext"]

            image_name = f"page{page_number+1}_img{img_index}.{image_ext}"
            image_path = os.path.join("sample_documents", image_name)

            os.makedirs("sample_documents", exist_ok=True)

            with open(image_path, "wb") as f:
                f.write(image_bytes)

            image_data = process_image(image_path)

            image_data["page"] = page_number + 1

            results["images"].append(image_data)

    return results


def parse_text_file(file_path):

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    return {
        "text_chunks": [
            {
                "page": 1,
                "text": text
            }
        ],
        "images": [],
        "tables": [],
        "metadata": {
            "document": os.path.basename(file_path)
        }
    }