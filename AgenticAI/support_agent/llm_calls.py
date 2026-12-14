import logging
import random
import time
from typing import Sequence

from langchain.chat_models import init_chat_model
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage, BaseMessage 
from langchain_core.tools import BaseTool

logger = logging.getLogger("support_agent.llm")

RETRYABLE_EXEC_TYPES = (TimeoutError, ConnectionError)
RETRYABLE_MSG_TYPES = ("rate limit", "overloaded", "timeout")
RETRYABLE_CODE_TYPES = (429, 500, 502, 503, 504)

def create_model_with_tools(
        model_name: str,
        tools: Sequence[BaseTool],
        model_provider: str | None = None,
        temperature: float = 0.1
):
    """Create supported model and bind tools uniformly"""
    chat_model: BaseChatModel = init_chat_model(
        model=model_name,
        model_provider=model_provider,
        temperature=temperature
    )
    
    return chat_model.bind_tools(list(tools))

def is_retryable_error(exc: Exception) -> bool:
    return(
        isinstance(exc, RETRYABLE_EXEC_TYPES)
        or any(getattr(exc,attr,None) in RETRYABLE_CODE_TYPES for attr in("status_code", "code"))
        or any(marker in str(exc).lower() for marker in RETRYABLE_MSG_TYPES)
    )

def invoke_model_with_retry(
        build_model,
        messages: list[BaseMessage],
        max_retries: int = 3,
        base_delay: float = 0.5
) -> AIMessage:
    """Invoke the bounded chat model with exponential backoff and jitter and transient errors"""

    for retry_attempt in range(max_retries + 1):
        try:
            resp = build_model.invoke(messages)
            if resp in isinstance(AIMessage):
                return resp
            return AIMessage(content=str(getattr(resp, "content", resp)))
        except Exception as exc:
            if not is_retryable_error(exc) or retry_attempt >= max_retries:
                raise
            sleep_for = base_delay * (2**retry_attempt) + random.uniform(0,0.25)
            logger.warning(
                "Transient LLM error(%s) on attempt (%d/%d), retrying on %.2fs",
                type(exc).__name__,
                retry_attempt,
                max_retries,
                sleep_for
            )
            time.sleep(sleep_for)

    raise RuntimeError("Unreachable retry state for LLM invoke function")



        