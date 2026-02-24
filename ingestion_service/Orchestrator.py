import os
from PIL import Image


class IngestionOrchestrator:
    def __init__(
        self,
        image_directory: str,
        mongo_client,
        ocr_engine,
        metadata_extractor,
        kafka_publisher,
        logger
    ):
        self.image_directory = image_directory
        self.mongo_client = mongo_client
        self.ocr_engine = ocr_engine
        self.metadata_extractor = metadata_extractor
        self.kafka_publisher = kafka_publisher
        self.logger = logger

    def run(self) -> None:
        self.logger.info("Starting ingestion process")

        for filename in os.listdir(self.image_directory):

            # מסנן רק קבצי תמונה
            if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            image_path = os.path.join(self.image_directory, filename)

            # יצירת image_id מתוך תוכן הקובץ (HASH)
            image_id = self.metadata_extractor.generate_image_id(image_path)

            self.logger.info(f"Processing image | image_id={image_id}")

            # 1. שליחת הבינארי ל־Mongo Loader
            self.mongo_client.upload_image(image_id, image_path)

            # 2. פתיחת התמונה לעיבוד מקומי
            img = Image.open(image_path)

            # 3. OCR
            text = self.ocr_engine.extract_text(img)

            # 4. Metadata
            metadata = self.metadata_extractor.extract_metadata(img, image_path)

            # 5. יצירת event
            event = {
                "image_id": image_id,
                "text": text,
                "metadata": metadata
            }

            # 6. שליחה ל־Kafka
            self.kafka_publisher.send(event)

        self.logger.info("Ingestion process finished")