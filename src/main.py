from fastapi import FastAPI
from routes import detect, sanitize, process

app = FastAPI()

app.include_router(detect.detect_router)
app.include_router(sanitize.sanitize_router)
app.include_router(process.process_router)