from unittest.mock import Mock


class FakeConnection:
    def __init__(self, channel):
        self._channel = channel

    def channel(self):
        return self._channel


def test_create_channel_deve_configurar_fila_e_consumo(monkeypatch, rabbitmq_env):
    # Arrange
    fake_channel = Mock()
    plain_credentials_mock = Mock(return_value="credentials")
    connection_parameters_mock = Mock(return_value="connection_parameters")
    blocking_connection_mock = Mock(return_value=FakeConnection(fake_channel))

    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.PlainCredentials", plain_credentials_mock)
    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.ConnectionParameters", connection_parameters_mock)
    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.BlockingConnection", blocking_connection_mock)

    from src.core.rabbitmq.consumer import RabbitMQConsumer

    # Act
    RabbitMQConsumer()

    # Assert
    plain_credentials_mock.assert_called_once_with(username="guest", password="guest")
    connection_parameters_mock.assert_called_once_with(
        host="localhost",
        port="5672",
        credentials="credentials",
    )
    blocking_connection_mock.assert_called_once_with("connection_parameters")
    fake_channel.queue_declare.assert_called_once_with(queue="queue_test", durable=True)
    fake_channel.basic_consume.assert_called_once()


def test_start_consuming_deve_iniciar_consumo(monkeypatch, rabbitmq_env):
    # Arrange
    fake_channel = Mock()
    blocking_connection_mock = Mock(return_value=FakeConnection(fake_channel))

    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.PlainCredentials", Mock(return_value="credentials"))
    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.ConnectionParameters", Mock(return_value="connection_parameters"))
    monkeypatch.setattr("src.core.rabbitmq.consumer.pika.BlockingConnection", blocking_connection_mock)

    from src.core.rabbitmq.consumer import RabbitMQConsumer

    consumer = RabbitMQConsumer()

    # Act
    consumer.start_consuming()

    # Assert
    fake_channel.start_consuming.assert_called_once()
