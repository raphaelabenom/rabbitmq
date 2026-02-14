from unittest.mock import Mock

from src.core.rabbitmq.callback import callback


def test_callback_deve_enviar_mensagem_para_telegram(monkeypatch):
    # Arrange
    send_message_mock = Mock()
    monkeypatch.setattr("src.core.rabbitmq.callback.send_telegram_message", send_message_mock)
    body = b'{"message": "mensagem de teste"}'

    # Act
    callback(None, None, None, body)

    # Assert
    send_message_mock.assert_called_once_with("mensagem de teste")
