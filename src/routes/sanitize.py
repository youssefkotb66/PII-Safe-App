from fastapi import FastAPI, APIRouter


sanitize_router = APIRouter(
    prefix="/pii-safe"
)


@sanitize_router.post("/sanitize")
def sanitize_pii():
    pass

