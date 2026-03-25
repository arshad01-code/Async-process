from fastapi import FastAPI
from app.api import auth, telemetry
from app.workers.rabbitmq_setup import setup_rabbitmq

app = FastAPI()

@app.on_event("startup")
def init():
    setup_rabbitmq()

app.include_router(auth.router, prefix="/auth")
app.include_router(telemetry.router, prefix="/api")