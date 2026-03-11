from fastapi import FastAPI, APIRouter
from models import DetectionResponse
from models import DetectRequest
from controllers import DetectionController

detect_router = APIRouter(
    prefix="/pii-safe"
)

@detect_router.post("/detect")
def detect_pii(request: DetectRequest):
    args = request.args
    input_= request.input

    detection_controller = DetectionController()

    detected_entities = detection_controller.detect_ner(input_)


    return DetectionResponse(entites=detected_entities)