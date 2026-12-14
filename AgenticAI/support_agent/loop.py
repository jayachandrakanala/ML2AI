import logging
import time
from typing import Annotated, Literal, TypedDict
from langchain_core.message import AIMessage, BaseMassage, ToolMessage
from langgraph.graph import START, END, StateGraph
from langgraph.graph.message import add_messages

from llm_calls import invoke_model_with_retry
from tools import invoke_tools_safely

logger = logging.getLogger("support_agent.loop")

class SupportAgentStage(TypedDict):
    messages: Annotated[list[BaseMassage], add_messages]
    steps: int
    deadline: float
    stop_reason: Literal["completed", "timeout", "max_steps_reached"] | None

def model_node(state: SupportAgentStage, build_model, max_steps: int) -> dict:
    if time.monotonic() >= state["deadline"]:
        logger.warning("Agent hit wall time before model step (%d)", state["steps"]+1)
        return {
            "stop_reason": "timeout",
            "messages":[
                AIMessage(
                    content="I ran out of time checking your order and payment status, try again"
                )
            ]
        }
    if state["steps"] >= max_steps:
        logger.warning("Agent reached max allowed steps (%d) before final answer", max_steps)
        return {
            "stop_reason": "max_steps_reached",
            "messages":[
                AIMessage(
                    content="I checked as much information as possible within the allowed steps. "
                            "Share your specific order id or payment id so I can help further."
                )
            ]
        }

    ai_msg = invoke_model_with_retry(build_model, state["messages"])
    next_step = state["steps"] + 1
    stop_reason = None if ai_msg.tool_calls else "completed"

    return{
        "messages": [ai_msg],
        "steps": next_step,
        "stop_reason": stop_reason
    }

def tool_node(state: SupportAgentStage, build_model, max_steps: int) -> dict:
    last_message = state["messages"][-1]
    tool_calls = getattr(last_message, "tool_calls", None) or []
    tool_messages: list[ToolMessage] = []