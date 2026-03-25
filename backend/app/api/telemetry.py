from fastapi import APIRouter
from app.schemas.telemetry import TelemetryIn
from app.workers.tasks import process_telemetry
from core.structlog import logger

router = APIRouter()

@router.post("/telemetry")
async def ingest(data: TelemetryIn):
    logger.info("received", data=data.model_dump())
    process_telemetry.delay(data.model_dump())
    return {"status": "queued"}