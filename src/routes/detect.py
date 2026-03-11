from fastapi import FastAPI, APIRouter


detect_router = APIRouter(
    prefix="/pii-safe"
)


@detect_router.post("/detect")
def detect_pii():
    pass

