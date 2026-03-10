from fastapi import FastAPI
from routes import detect, sanitize

app = FastAPI()

app.include_router(detect.detect_router)
app.include_router(sanitize.sanitize_router)