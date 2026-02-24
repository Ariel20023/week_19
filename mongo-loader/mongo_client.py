import gridfs
from pymongo import MongoClient


class MongoClientWrapper:
    def __init__(self, mongo_uri: str, db_name: str, logger):
        self.logger = logger
        self.client = MongoClient(mongo_uri)
        self.db = self.client[db_name]

        # GridFS handler
        self.fs = gridfs.GridFS(self.db)

    def save_image(self, image_id: str, data: bytes) -> None:
        """
        Save image binary data to MongoDB using GridFS.
        The image_id is used as the filename in GridFS.
        """
        self.logger.info(f"Saving image to GridFS | image_id={image_id}")

        self.fs.put(
            data,
            filename=image_id
        )