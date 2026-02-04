from celery.result import AsyncResult
from app.model.ocr import ImageBase64
from app.services.ocr import create_task, app as celery_app

from app.routers.ocr import router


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
    task = create_task.delay(img.img_body_base64)
    return {"task_id": task.id}