import os
import time
import base64
import pytesseract
from celery import Celery


broker_url = os.environ.get("CELERY_BROKER_URL", "redis://redis:6379/0")
result_backend = os.environ.get("CELERY_RESULT_BACKEND", "redis://redis:6379/0")

app = Celery(
    'tesseract',
    broker=broker_url,
    backend=result_backend
)

app.conf.update(
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,
    broker_connection_retry_on_startup=True
)

@app.task(name="start_ocr_preprocess")
def start_ocr_preprocess(img: str):
    with open("img.jpg",'wb') as f:
        f.write(base64.b64decode(img))
    text = pytesseract.image_to_string("img.jpg")
    # TODO: Don't understand why. I only copy from the guideline
    time.sleep(30)
    os.remove("img.jpg")
    return text