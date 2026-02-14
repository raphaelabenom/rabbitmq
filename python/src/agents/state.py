from typing import TypedDict


class ConversationState(TypedDict, total=False):
    incoming_message: str
    chat_id: str | None
    response: str
    error: str | None
    used_fallback: bool
