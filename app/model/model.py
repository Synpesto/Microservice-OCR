# import uuid
from typing import Dict, Any
# from odmantic import Model, Field
from app.db.base_class import BaseModel

class OcrFile(BaseModel):
    file_name: str
    ocr_result: Dict[str, Any]
