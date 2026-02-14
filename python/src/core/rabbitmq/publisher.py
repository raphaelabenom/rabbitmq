import json
import os

import pika
from dotenv import load_dotenv

load_dotenv()


class RabbitMQPublisher:
    def __init__(self) -> None:
        self.__host = os.getenv("RABBITMQ_HOST")
        self.__port = os.getenv("RABBITMQ_PORT")
        self.__username = os.getenv("RABBITMQ_USERNAME")
        self.__password = os.getenv("RABBITMQ_PASSWORD")
        self.__exchange = os.getenv("RABBITMQ_EXCHANGE")
        self.__routing_key = ""
        self.__channel = self.create_channel()

    def create_channel(self):
        connection_params = pika.ConnectionParameters(
            host=self.__host,
            port=self.__port,
            credentials=pika.PlainCredentials(
                username=self.__username, password=self.__password
            ),
        )

        channel = pika.BlockingConnection(connection_params).channel()
        return channel

    def send_message(self, body: dict):
        self.__channel.basic_publish(
            exchange=self.__exchange,
            routing_key=self.__routing_key,
            body=json.dumps(body),
            properties=pika.BasicProperties(
                content_type="application/json",
                delivery_mode=2,
                # Propriedade padrão do rabbitmq para mensagens persistentes
            ),
        )
        print(f"Mensagem enviada: {body}")


def main() -> None:
    publisher = RabbitMQPublisher()
    publisher.send_message({"message": "Estou escrevendo do publisher.py"})


if __name__ == "__main__":
    main()
