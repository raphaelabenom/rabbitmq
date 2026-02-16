from langgraph.graph import END, START, StateGraph
from pydantic_ai import Agent
from src.agents.prompts import SYSTEM_PROMPT
from src.agents.state import ConversationState
from src.agents.tools import build_fallback_response, normalize_message
from src.core.settings import get_settings


def _build_agent() -> Agent[str, str]:
    model_name = "openai:gpt-4o-mini"
    return Agent(model_name, system_prompt=SYSTEM_PROMPT)


def generate_agent_reply(message: str) -> tuple[str, bool]:
    openai_key = get_settings().OPENAI_API_KEY

    if not openai_key:
        return build_fallback_response(message), True
    try:
        agent = _build_agent()
        result = agent.run_sync(message)
        reply = str(result.output).strip()
        if not reply:
            return build_fallback_response(message), True
        return reply, False
    except Exception:
        return build_fallback_response(message), True


def validate_input_node(state: ConversationState) -> ConversationState:
    incoming_message = normalize_message(state.get("incoming_message", ""))
    if not incoming_message:
        return {
            "error": "Mensagem vazia.",
            "response": "Não recebi sua mensagem. Pode enviar novamente?",
            "used_fallback": True,
        }

    return {
        "incoming_message": incoming_message,
        "chat_id": state.get("chat_id"),
    }


def generate_response_node(state: ConversationState) -> ConversationState:
    if state.get("error"):
        return {
            "response": state.get(
                "response", "Não foi possível processar sua mensagem."
            ),
            "used_fallback": True,
        }

    response, used_fallback = generate_agent_reply(state["incoming_message"])
    return {
        "response": response,
        "used_fallback": used_fallback,
    }


def _build_graph():
    workflow = StateGraph(ConversationState)

    workflow.add_node("validate_input", validate_input_node)
    workflow.add_node("generate_response", generate_response_node)
    workflow.add_edge(START, "validate_input")
    workflow.add_edge("validate_input", "generate_response")
    workflow.add_edge("generate_response", END)

    return workflow.compile()


graph = _build_graph()


def run_conversation(payload: dict) -> dict:
    initial_state: ConversationState = {
        "incoming_message": str(payload.get("message", "")),
        "chat_id": (
            str(payload.get("chat_id")) if payload.get("chat_id") is not None else None
        ),
    }

    final_state = graph.invoke(initial_state)

    return {
        "chat_id": final_state.get("chat_id"),
        "response": final_state.get("response", "Não foi possível gerar resposta."),
        "used_fallback": final_state.get("used_fallback", True),
    }
