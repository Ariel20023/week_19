import pytesseract
from PIL import Image

class OCREngine:
    def __init__(self, logger):
        self.logger = logger

    def extract_text(self, image: Image.Image) -> str:
        self.logger.info("Starting OCR")

        text = pytesseract.image_to_string(image)

        self.logger.info("OCR finished")
        return text
    


    