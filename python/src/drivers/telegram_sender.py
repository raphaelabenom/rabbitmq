import requests
from src.core.settings import get_settings


def send_telegram_message(message: str, chat_id: str | None = None) -> None:
    if not message:
        raise ValueError("A mensagem não pode ser vazia.")

    TELEGRAM_BOT_TOKEN = get_settings().TELEGRAM_BOT_TOKEN
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("O token do bot do Telegram não está definido.")

    TARGET_CHAT_ID = get_settings().TELEGRAM_CHAT_ID
    if not TARGET_CHAT_ID:
        raise ValueError("O ID do chat do Telegram não está definido.")

    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {"chat_id": TARGET_CHAT_ID, "text": message}
    response = requests.post(url, json=payload)

    if response.status_code != 200:
        raise Exception(f"Erro ao enviar mensagem: {response.text}")
    return response.json()
