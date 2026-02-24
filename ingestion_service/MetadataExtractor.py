import os
import hashlib
from PIL import Image

class MetadataExtractor:
    def __init__(self, logger):
        self.logger = logger


    def generate_image_id(self, path: str) -> str:
        self.logger.info("Generating image ID")
        with open(path, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()


    def extract_metadata(self, img: Image.Image, path: str) -> dict:
        self.logger.info("Extracting metadata")
        return {
            "bytes_size_file": os.path.getsize(path),
            "width": img.width,
            "height": img.height,
            "format_file": img.format
        }
    



