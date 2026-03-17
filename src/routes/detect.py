from fastapi import FastAPI, APIRouter, Depends
from models.responses import DetectionResponse
from models.requests import DetectRequest
from controllers import DetectionController
from dependencies import get_detection_controller

detect_router = APIRouter(
    prefix="/pii-safe"
)

@detect_router.post("/detect")
def detect(request: DetectRequest,
               detection_controller: DetectionController 
               = Depends(get_detection_controller)):
    
    args = request.args
    text= request.text

    detected_entities = detection_controller.detect_ner(text)


    return DetectionResponse(entites=detected_entities)