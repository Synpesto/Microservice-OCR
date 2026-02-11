import os
import time
import requests
import json
from app.model.ocr import PreProsImgResponse
from celery import Celery



app = Celery('ocr_worker', broker=os.environ.get("CELERY_BROKER_URL"))

app.conf.update(
    task_serializer='json',
    result_serializer='json',
    accept_content=['json'],
    timezone='UTC',
    enable_utc=True,
    broker_connection_retry_on_startup=True
)

def check_until_done(url):
    attempts = 0
    while True:
        response = requests.get(url)
        if response.status_code == 200 and response.json()['task_status'] == "PENDING" and attempts < 60:
            time.sleep(1)
            attempts+=1

        elif response.status_code == 200 and response.json()['task_status'] == "SUCCESS":
            return True
        else:
            return False


def convert_img_to_bin(img):
    response = requests.post(url = "http://img_prepro:8000/api/v1/img_prep/img", json={"img_body_base64": img})
    task = response.json()
    if check_until_done("http://img_prepro:8000/api/v1/img_prep/status" + f"/{task['taskId']}"):
        url = "http://img_prepro:8000/api/v1/img_prep/img" + f"/{task['taskId']}"
        response = requests.get(url)
        return response.json()['img']
    raise Exception("Sorry, something went wrong")


def get_ocr_text(img):
    response = requests.post(url = "http://tesseract:8000/api/v1/tesseract/img", json={"img_body_base64": img})
    task = response.json()
    if check_until_done("http://tesseract:8000/api/v1/tesseract/status" + f"/{task['taskId']}"):
        url = "http://tesseract:8000/api/v1/tesseract/text" + f"/{task['taskId']}"
        response = requests.get(url)
        return response.json()['text']
    raise Exception("Sorry, something went wrong")



@app.task(name="create_task")
def create_task(img: str):
    try:
        bin_img = convert_img_to_bin(img)
        text = get_ocr_text(bin_img)
        return text
    except Exception as e:
        print(e)
        return {"error": str(e)}