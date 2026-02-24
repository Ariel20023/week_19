import os


class MongoLoaderConfig:
    def __init__(self, logger):
        self.logger = logger
        self.mongo_uri = os.getenv("MONGO_URI")
        self.mongo_db = os.getenv("MONGO_DB", "images_db")
        # self.mongo_collection = os.getenv("MONGO_COLLECTION", "images")

    def validate(self):
        if not self.mongo_uri:
            raise ValueError("MONGO_URI is required")

        self.logger.info("MongoLoaderConfig validated successfully")