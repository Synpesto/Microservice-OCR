from contextlib import asynccontextmanager

from fastapi import FastAPI
# from app.routers import (
#     ocr,
#     image_preprocess,
#     tesseract
# )

from app.controllers import (
    ImagePreprocessController,
    OCRController,
    TesseractController,
)


@asynccontextmanager
async def app_init(app: FastAPI):
    app.include_router(ImagePreprocessController.router)
    app.include_router(OCRController.router)
    app.include_router(TesseractController.router)
    yield
app = FastAPI(
    root_path="/api/v1",
    lifespan=app_init
)

@app.get("/")
async def root():
    return {"message": "Hello World"}