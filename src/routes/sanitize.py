from fastapi import FastAPI, APIRouter, Depends, HTTPException
from models.responses import SanitizerResponse
from models.requests import SanitizerRequest
from dependencies import get_pipeline
from pipeline import PipeLine

sanitize_router = APIRouter(
    prefix="/pii-safe"
)


@sanitize_router.post("/sanitize")
def sanitize(request: SanitizerRequest,
                 pipeline: PipeLine = Depends(get_pipeline)) -> SanitizerResponse:
    
    try:
        text = request.text
        operation = request.operation
        args = request.args

        result = pipeline.process(text, operation, args)

        return SanitizerResponse(
            sanitized_text=result["sanitized_text"],
            entities=result["entities"],
            risk_score=result["risk_score"]
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
