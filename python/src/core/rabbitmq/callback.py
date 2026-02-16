import json

from src.agents.graph import run_conversation
from src.drivers.telegram_sender import send_telegram_message


def callback(ch, method, properties, body):
    msg = body.decode("utf-8")
    formatted_msg = json.loads(msg)
    agent_output = run_conversation(formatted_msg)
    response_text = agent_output.get("response", "Não foi possível gerar uma resposta.")
    target_chat_id = agent_output.get("chat_id")
    print(f"Resposta gerada para chat {target_chat_id}:", response_text)
    send_telegram_message(response_text, chat_id=target_chat_id)
