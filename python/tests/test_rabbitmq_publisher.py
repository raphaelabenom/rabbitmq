import json
from unittest.mock import Mock


class FakeConnection:
    def __init__(self, channel):
        self._channel = channel

    def channel(self):
        return self._channel


def test_create_channel_deve_criar_canal_com_credenciais(monkeypatch, rabbitmq_env):
    # Arrange
    fake_channel = Mock()
    plain_credentials_mock = Mock(return_value="credentials")
    connection_parameters_mock = Mock(return_value="connection_parameters")
    blocking_connection_mock = Mock(return_value=FakeConnection(fake_channel))

    monkeypatch.setattr("src.core.rabbitmq.publisher.pika.PlainCredentials", plain_credentials_mock)
    monkeypatch.setattr("src.core.rabbitmq.publisher.pika.ConnectionParameters", connection_parameters_mock)
    monkeypatch.setattr("src.core.rabbitmq.publisher.pika.BlockingConnection", blocking_connection_mock)

    from src.core.rabbitmq.publisher import RabbitMQPublisher

    # Act
    RabbitMQPublisher()

    # Assert
    plain_credentials_mock.assert_called_once_with(username="guest", password="guest")
    connection_parameters_mock.assert_called_once_with(
        host="localhost",
        port="5672",
        credentials="credentials",
    )
    blocking_connection_mock.assert_called_once_with("connection_parameters")


def test_send_message_deve_publicar_payload_json(monkeypatch, rabbitmq_env):
    # Arrange
    fake_channel = Mock()
    monkeypatch.setattr("src.core.rabbitmq.publisher.pika.PlainCredentials", Mock(return_value="credentials"))
    monkeypatch.setattr("src.core.rabbitmq.publisher.pika.ConnectionParameters", Mock(return_value="connection_parameters"))
    monkeypatch.setattr(
        "src.core.rabbitmq.publisher.pika.BlockingConnection",
        Mock(return_value=FakeConnection(fake_channel)),
    )
    monkeypatch.setattr(
        "src.core.rabbitmq.publisher.pika.BasicProperties",
        lambda **kwargs: kwargs,
    )

    from src.core.rabbitmq.publisher import RabbitMQPublisher

    publisher = RabbitMQPublisher()
    payload = {"message": "teste"}

    # Act
    publisher.send_message(payload)

    # Assert
    fake_channel.basic_publish.assert_called_once_with(
        exchange="exchange_test",
        routing_key="",
        body=json.dumps(payload),
        properties={"content_type": "application/json", "delivery_mode": 2},
    )
