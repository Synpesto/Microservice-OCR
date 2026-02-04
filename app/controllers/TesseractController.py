from app.routers.tesseract import router
from celery.result import AsyncResult
from app.model.tesseract import ImageBase64


from app.services.tesseract import start_ocr_preprocess, app as celery_app

@router.get("/status/{task_id}")
async def get_status(task_id):
    task_result = AsyncResult(task_id, app=celery_app)
    return {"task_status": task_result.status}


@router.get("/text/{task_id}")
async def get_text(task_id):
    task_result = AsyncResult(task_id, app=celery_app)
    result = task_result.result
    if result is None:
        return {"error": "Task not completed or not found"}
    return {"text": result}


@router.post("/img")
async def create_item(img: ImageBase64):
    task = start_ocr_preprocess.delay(img.img_body_base64)
    return {"task_id": task.id}