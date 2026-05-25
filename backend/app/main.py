from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.detection.yolo_detector import detect_objects
from app.routes.video import router as video_router
from app.routes.alerts import router as alert_router
from app.routes.threats import router as threat_router

from app.database.db import engine, Base

# IMPORTANT:
# Import model BEFORE create_all
from app.models.threat_model import Threat

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Women Safety Analytics"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(video_router)
app.include_router(alert_router)
app.include_router(threat_router)


@app.get("/")
def home():
    return {
        "message": "Women Safety Analytics Running"
    }