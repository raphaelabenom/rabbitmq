from src.agents.prompts import FALLBACK_PREFIX


def normalize_message(message: str) -> str:
    return message.strip()


def build_fallback_response(message: str) -> str:
    normalized = normalize_message(message)
    return f"{FALLBACK_PREFIX}: recebi '{normalized}'. Como posso ajudar melhor?"
