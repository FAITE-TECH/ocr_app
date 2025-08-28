import pytesseract
from PIL import Image
from pdf2image import convert_from_bytes
from typing import List, Optional


class OCREngine:
    def __init__(self, tesseract_cmd: Optional[str] = None):
        if tesseract_cmd:
            pytesseract.pytesseract.tesseract_cmd = tesseract_cmd

    def image_to_text(self, image: Image.Image, lang: str = "eng") -> str:
        return pytesseract.image_to_string(image, lang=lang)

    def pdf_to_text(self, file_bytes: bytes, lang: str = "eng") -> List[str]:
        pages = convert_from_bytes(file_bytes)
        results = []
        for i, page in enumerate(pages):
            text = self.image_to_text(page, lang=lang)
            results.append(text)
        return results
