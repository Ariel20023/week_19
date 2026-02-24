from IngestionConfig import IngestionConfig
from MongoLoaderClient import MongoLoaderClient
from Orchestrator import IngestionOrchestrator
from MetadataExtractor import MetadataExtractor
from OCREngine import OCREngine
from KafkaPublisher import KafkaPublisher
from logger import setup_logger
from fastapi import FastAPI

app = FastAPI()

# 1. יצירת logger
logger = setup_logger()
logger.info("Starting Ingestion Service")

# 2. טעינת קונפיגורציה
config = IngestionConfig(logger)
config.validate()

# 3. יצירת רכיבים (מופעים)
mongo_client = MongoLoaderClient(
    config.mongo_loader_url,
    logger
)

metadata_extractor = MetadataExtractor(logger)

ocr_engine = OCREngine(logger)

kafka_publisher = KafkaPublisher(
    config.kafka_bootstrap_servers,
    config.kafka_topic_raw,
    logger
)

# 4. יצירת Orchestrator
orchestrator = IngestionOrchestrator(
    image_directory=config.image_directory,
    mongo_client=mongo_client,
    ocr_engine=ocr_engine,
    metadata_extractor=metadata_extractor,
    kafka_publisher=kafka_publisher,
    logger=logger
)


@app.post("/ingest")
def ingest():
    logger.info("Ingestion endpoint called")
    orchestrator.run()
    return {"status": "ingestion completed"}


