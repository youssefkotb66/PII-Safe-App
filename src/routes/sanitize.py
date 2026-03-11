from fastapi import FastAPI, APIRouter
from controllers import SanitizationController, DetectionController
from models import SanitizerResponse, SanitizerRequest
from config import Settings, get_settings

sanitize_router = APIRouter(
    prefix="/pii-safe"
)

app_settings: Settings = get_settings()
sanitization_controller = SanitizationController(app_settings.POLICY_FILE)

@sanitize_router.post("/sanitize")
def sanitize_pii(request: SanitizerRequest) -> SanitizerResponse:
    
    text = request.text
    operation = request.operation
    entities = request.entities
    args = request.args
    sanitized_text = sanitization_controller.sanitize(text, entities, operation)


    response = SanitizerResponse(sanitized_text=sanitized_text, 
                                 entities=entities,
                                 risk_score=[])
    

    return response