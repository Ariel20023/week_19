from fastapi import FastAPI, UploadFile, File, Query, HTTPException

from logger import setup_logger
from config import MongoLoaderConfig
from mongo_client import MongoClientWrapper

app = FastAPI()

# ===== init =====
logger = setup_logger()
logger.info("Starting Mongo Loader Service")

config = MongoLoaderConfig(logger)
config.validate()

mongo_client = MongoClientWrapper(
    mongo_uri=config.mongo_uri,
    db_name=config.mongo_db,
    logger=logger,
)

# ===== endpoints =====

@app.post("/upload")
async def upload_image(
    image_id: str = Query(...),
    file: UploadFile = File(...)
):
    if not image_id:
        raise HTTPException(status_code=400, detail="image_id is required")

    data = await file.read()
    mongo_client.save_image(image_id=image_id, data=data)



    return {"status": "saved", "image_id": image_id}