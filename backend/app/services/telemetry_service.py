from app.db.session import SessionLocal
from app.db.models import Telemetry

def save_to_db(data: dict):
    db = SessionLocal()
    try:
        record = Telemetry(**data)
        db.add(record)
        db.commit()
    finally:
        db.close()