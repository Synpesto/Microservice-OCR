FROM python:3.11
LABEL authors="lahungthinh"

WORKDIR /app

# Copy requirements from the correct path
COPY ./requirements.txt /app/requirements.txt

# pip install path
RUN apt-get update && apt-get install ffmpeg libsm6 libxext6  -y && \
    apt-get clean && apt-get -y install tesseract-ocr
RUN pip install --no-cache-dir --upgrade -r /app/requirements.txt && rm -rf /root/.cache/pip

# Copy the entire app directory
COPY . .

# Use the correct command format
CMD ["fastapi", "run", "main.py", "--port", "80", "--reload"]