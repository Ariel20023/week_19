import os


class IngestionConfig:
    def __init__(self, logger):
        self.logger = logger

        self.image_directory = os.getenv("IMAGE_DIRECTORY")

        self.kafka_bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS")
        self.kafka_topic_raw = os.getenv("KAFKA_TOPIC_RAW")

        self.mongo_loader_url = os.getenv("MONGO_LOADER_URL")

    def validate(self) -> None:
        missing = []

        if not self.image_directory:
            missing.append("IMAGE_DIRECTORY")

        if not self.kafka_bootstrap_servers:
            missing.append("KAFKA_BOOTSTRAP_SERVERS")

        if not self.kafka_topic_raw:
            missing.append("KAFKA_TOPIC_RAW")

        if not self.mongo_loader_url:
            missing.append("MONGO_LOADER_URL")

        if missing:
            msg = f"Missing required environment variables: {', '.join(missing)}"
            self.logger.error(msg)
            raise ValueError(msg)

        self.logger.info("IngestionConfig validated successfully")