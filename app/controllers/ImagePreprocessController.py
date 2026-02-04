from app.services.img_preprocess import app as celery_app


from app.routers.image_preprocess import router
from celery.result import AsyncResult
from app.model.img_preprocess import ImageBase64

from app.services.img_preprocess import start_img_preprocess

@router.get("/status/{task_id}")
async def get_status(task_id):
    task_result = AsyncResult(task_id, app=celery_app)
    result = task_result.result
    if result is None:
        return {"error:", "Task not completed or not found"}
    return {"img": result}


@router.get("/img/{task_id}")
async def get_img(task_id):
    task_result = AsyncResult(task_id, app=celery_app)
    return {"img": task_result.result}


@router.post("/img")
async def create_item(img: ImageBase64):
    task = start_img_preprocess.delay(img.img_body_base64)
    return {"task_id": task.id}