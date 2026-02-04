OCR Microservices with Celery & Redis, FastAPI and Tesseract
A distributed OCR (Optical Character Recognition) system built with FastAPI that uses Celery workers and Redis as a message broker to handle asynchronous image preprocessing and text extraction tasks. The system consists of three main services:
- Image Preprocessing Service: Prepares images for OCR processing
- Tesseract Service: Performs OCR using Tesseract engine
- OCR Service: Coordinates the OCR pipeline
- All services are containerized with Docker and communicate asynchronously through Redis, enabling scalable and efficient document processing.