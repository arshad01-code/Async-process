from app.workers.celery_app import celery_app
from app.core.structlog import logger
from app.services.telemetry_service import save_to_db
import pika
import json

def send_to_retry(data):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )
    channel = connection.channel()

    channel.basic_publish(
        exchange='',
        routing_key='telemetry_retry',
        body=json.dumps(data),
        properties=pika.BasicProperties(
            delivery_mode=2
        )
    )
    connection.close()


@celery_app.task(bind=True, max_retries=3)
def process_telemetry(self, data):
    try:
        logger.info("processing", data=data)

        # simulate failure condition
        if data.get("fail"):
            raise Exception("Simulated failure")

        save_to_db(data)

    except Exception as e:
        logger.error("failed", error=str(e))

        if self.request.retries < self.max_retries:
            send_to_retry(data)   # send to retry queue
        else:
            raise e  # goes to DLQ