from fastapi import FastAPI, APIRouter, Depends, HTTPException
from models.responses import ProcessResponse
from models.requests import ProcessRequest
from dependencies import get_pipeline
from pipeline import PipeLine

process_router = APIRouter(
    prefix="/pii-safe"
)


@process_router.post("/process")
def process(request: ProcessRequest,
            pipeline: PipeLine = Depends(get_pipeline)) -> ProcessResponse:
    
    try:
        text = request.text
        operation = request.operation
        args = request.args
        print(f"Txt: ", text)
        result = pipeline.process(text, operation, args)

        return ProcessResponse(
            sanitized_text=result["sanitized_text"],
            entities=result["entities"],
            risk_score=[result["risk_score"]]
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
