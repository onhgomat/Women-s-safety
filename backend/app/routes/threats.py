from fastapi import APIRouter

from app.database.db import SessionLocal
from app.models.threat_model import Threat

router = APIRouter()


@router.post("/add-threat")
def add_threat():

    db = SessionLocal()

    threat = Threat(
        threat_type="Weapon",
        message="Knife detected",
        location="Main Gate",
        camera_id="CAM_01",
        severity="High"
    )

    db.add(threat)

    db.commit()

    db.refresh(threat)

    return {
        "message": "Threat Added",
        "id": threat.id
    }


@router.get("/threats")
def get_threats():

    db = SessionLocal()

    threats = db.query(Threat).all()

    return threats