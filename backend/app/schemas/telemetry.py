from pydantic import BaseModel

class TelemetryIn(BaseModel):
    device_id: int
    data: dict