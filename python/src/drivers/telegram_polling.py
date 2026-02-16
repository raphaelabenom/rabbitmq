import time
from typing import Any

import requests
from src.core.rabbitmq.publisher import RabbitMQPublisher
from src.core.settings import get_settings


def _build_queue_payload(update: dict[str, Any]) -> dict[str, Any] | None:
    message_obj = update.get("message") or update.get("edited_message")
    if not isinstance(message_obj, dict):
        return None

    text = message_obj.get("text")
    chat = message_obj.get("chat", {})
    chat_id = chat.get("id") if isinstance(chat, dict) else None

    if not text or chat_id is None:
        return None

    return {
        "message": str(text),
        "chat_id": str(chat_id),
        "update_id": update.get("update_id"),
        "message_id": message_obj.get("message_id"),
    }


def fetch_updates(offset: int | None, timeout: int = 30) -> list[dict[str, Any]]:
    token = get_settings().TELEGRAM_BOT_TOKEN
    if not token:
        raise Exception("TELEGRAM_BOT_TOKEN não configurado no .env")

    endpoint = f"https://api.telegram.org/bot{token}/getUpdates"

    payload: dict[str, Any] = {"timeout": timeout}
    if offset is not None:
        payload["offset"] = offset

    response = requests.get(endpoint, params=payload, timeout=timeout + 5)
    if response.status_code != 200:
        raise Exception(f"Erro ao consultar updates: {response.text}")

    data = response.json()
    if not data.get("ok"):
        raise Exception(f"Telegram retornou erro: {data}")

    result = data.get("result", [])
    if not isinstance(result, list):
        return []

    return result


def process_updates_once(
    offset: int | None, publisher: RabbitMQPublisher
) -> int | None:
    updates = fetch_updates(
        offset=offset,
        timeout=30,
    )
    next_offset = offset

    for update in updates:
        update_id = update.get("update_id")
        if not isinstance(update_id, int):
            continue

        payload = _build_queue_payload(update)

        if payload is None:
            next_offset = update_id + 1
            continue

        publisher.send_message(payload)
        print(f"Mensagem enviada para a fila: {payload}")
        next_offset = update_id + 1

    return next_offset


def run_polling() -> None:
    publisher = RabbitMQPublisher()
    offset: int | None = None
    print("Iniciando Telegram polling... (Ctrl+C para sair)")
    while True:
        try:
            offset = process_updates_once(offset, publisher)
        except KeyboardInterrupt:
            print("Polling finalizado.")
            break
        except Exception as exc:
            print(f"Erro no polling: {exc}")
            time.sleep(3)


def main() -> None:
    run_polling()


if __name__ == "__main__":
    main()
