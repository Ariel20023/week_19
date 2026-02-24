from __future__ import annotations

import os
import requests


class MongoLoaderClient:
    def __init__(self, base_url: str, logger):
        self.base_url = base_url.rstrip("/")
        self.logger = logger

    def upload_image(self, image_id: str, image_path: str) -> None:
     
        if not image_id:
            raise ValueError("image_id is required")
        #בודק אם הנתיב קיים ואם הוא קובץ
        if not image_path or not os.path.isfile(image_path):
            raise FileNotFoundError(f"Image path not found: {image_path}")

        url = f"{self.base_url}/upload"
        self.logger.info(f"Uploading image to Mongo Loader | image_id={image_id}")

        with open(image_path, "rb") as f:
            files = {"file": (os.path.basename(image_path), f, "application/octet-stream")}
            params = {"image_id": image_id}

            resp = requests.post(url, params=params, files=files, timeout=30)

        if not resp.ok:
            self.logger.error(f"Mongo Loader upload failed | status={resp.status_code} | body={resp.text}")
            resp.raise_for_status()

        self.logger.info(f"Mongo Loader upload success | image_id={image_id} | status={resp.status_code}")