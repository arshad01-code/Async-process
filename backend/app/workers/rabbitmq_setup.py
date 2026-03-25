import pika

def setup_rabbitmq():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host="rabbitmq")
    )
    channel = connection.channel()

    # Dead Letter Exchange
    channel.exchange_declare(exchange='dlx', exchange_type='direct')

    # Dead Letter Queue
    channel.queue_declare(queue='telemetry_dlq', durable=True)
    channel.queue_bind(
        exchange='dlx',
        queue='telemetry_dlq',
        routing_key='failed'
    )

    # Retry Exchange
    channel.exchange_declare(exchange='retry_exchange', exchange_type='direct')

    # Retry Queue (TTL = 10 sec)
    channel.queue_declare(
        queue='telemetry_retry',
        durable=True,
        arguments={
            "x-message-ttl": 10000,  # 10 seconds delay
            "x-dead-letter-exchange": "",
            "x-dead-letter-routing-key": "telemetry_queue"
        }
    )

    # Main Queue
    channel.queue_declare(
        queue='telemetry_queue',
        durable=True,
        arguments={
            "x-dead-letter-exchange": "dlx",
            "x-dead-letter-routing-key": "failed"
        }
    )

    connection.close()