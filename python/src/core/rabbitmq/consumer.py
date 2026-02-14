import os

import pika
from dotenv import load_dotenv

from src.core.rabbitmq.callback import callback

load_dotenv()


class RabbitMQConsumer:
    def __init__(self) -> None:
        self.__host = os.getenv("RABBITMQ_HOST")
        self.__port = os.getenv("RABBITMQ_PORT")
        self.__username = os.getenv("RABBITMQ_USERNAME")
        self.__password = os.getenv("RABBITMQ_PASSWORD")
        self.__queue = os.getenv("RABBITMQ_QUEUE")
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
        channel.queue_declare(queue=self.__queue, durable=True)
        channel.basic_consume(
            queue=self.__queue, auto_ack=True, on_message_callback=callback
        )

        return channel

    def start_consuming(self):
        print("Sistema de consumo ativo...")
        self.__channel.start_consuming()


# Notas de rodapé:

# Quando não temos o bind da queue com o exchange, precisamos declarar a queue para que ela exista no RabbitMQ

# channel.queue_bind(queue=self.__queue, exchange=os.getenv("RABBITMQ_EXCHANGE"))

# DURABLE: Faz com que a fila seja persistente, ou seja, mesmo que o RabbitMQ seja reiniciado, a fila e as mensagens nela contidas não serão perdidas

# AUTO_ACK: Faz com que o RabbitMQ considere a mensagem como processada assim que ela for entregue para o consumidor, sem esperar por uma confirmação explícita do consumidor. Isso pode ser útil em cenários onde a velocidade de processamento é mais importante do que a garantia de entrega, mas pode levar à perda de mensagens se o consumidor falhar antes de processar a mensagem.

# ON_MESSAGE_CALLBACK: Especifica a função de callback que será chamada sempre que uma nova mensagem for recebida na fila. Essa função deve aceitar quatro parâmetros: ch (canal), method (informações sobre a mensagem), properties (propriedades da mensagem) e body (conteúdo da mensagem). O RabbitMQ chamará essa função automaticamente para cada mensagem recebida, permitindo que o consumidor processe as mensagens conforme necessário.

# O método decode() é usado para converter os bytes recebidos em uma string legível. O RabbitMQ envia as mensagens como bytes, e o decode() é necessário para interpretar esses bytes como texto. Sem o decode(), a mensagem seria exibida como uma sequência de bytes, o que não é útil para leitura humana.
