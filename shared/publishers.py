import os
import pika
import logging
from shared.interfaces import IMessagePublisher

def load_env_file():
    # Helper to load .env file manually without external libraries (DIP/SRP)
    env_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    if os.path.exists(env_path):
        try:
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, val = line.split("=", 1)
                        # Set in os.environ if not already set (respects host overrides)
                        key = key.strip()
                        val = val.strip()
                        if key not in os.environ:
                            os.environ[key] = val
        except Exception as e:
            logging.warning(f"Could not load .env file manually: {str(e)}")

class RabbitMqPublisher(IMessagePublisher):
    def __init__(self):
        load_env_file()
        self.host = os.getenv("RABBITMQ_HOST")
        self.port = int(os.getenv("RABBITMQ_PORT", "5672"))
        self.user = os.getenv("RABBITMQ_USER")
        self.password = os.getenv("RABBITMQ_PASSWORD")
        self.queue = os.getenv("RABBITMQ_QUEUE", "hello_greetings")

    def publish(self, message: str) -> bool:
        if not all([self.host, self.user, self.password]):
            logging.warning("RabbitMQ credentials are not fully configured in environment variables or .env file. Skipping publish.")
            return False
        try:
            credentials = pika.PlainCredentials(self.user, self.password)
            parameters = pika.ConnectionParameters(
                host=self.host,
                port=self.port,
                credentials=credentials,
                connection_attempts=3,
                retry_delay=2
            )
            connection = pika.BlockingConnection(parameters)
            channel = connection.channel()
            channel.queue_declare(queue=self.queue, durable=True)
            channel.basic_publish(
                exchange='',
                routing_key=self.queue,
                body=message,
                properties=pika.BasicProperties(
                    delivery_mode=2,  # make message persistent
                )
            )
            connection.close()
            logging.info(f"Message successfully published to RabbitMQ queue '{self.queue}': {message}")
            return True
        except Exception as e:
            logging.error(f"Failed to publish message to RabbitMQ: {str(e)}")
            return False

class LoggerPublisher(IMessagePublisher):
    def publish(self, message: str) -> bool:
        logging.info(f"[Mock Publisher] Event generated: {message}")
        return True

