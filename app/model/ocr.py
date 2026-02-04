from odmantic import Model

class ImageBase64(Model):
    img_body_base64: str

class PreProsImgResponse(Model):
    task_id: str