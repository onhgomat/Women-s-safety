from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.db import Base


class Threat(Base):

    __tablename__ = "threats"

    id = Column(Integer, primary_key=True, index=True)

    threat_type = Column(
        String,
        nullable=False
    )

    message = Column(
        String,
        nullable=False
    )

    location = Column(
        String,
        nullable=True
    )

    camera_id = Column(
        String,
        nullable=True
    )

    severity = Column(
        String,
        default="Medium"
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    status = Column(
        String,
        default="Active"
    )