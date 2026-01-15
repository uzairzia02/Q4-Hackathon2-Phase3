import logging
from datetime import datetime
from typing import Any, Dict


# Set up logging configuration
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def log_chat_operation(
    user_id: str, 
    operation: str, 
    details: Dict[str, Any] = None,
    conversation_id: int = None
):
    """
    Log chat operations with relevant details
    """
    timestamp = datetime.utcnow().isoformat()
    
    log_data = {
        "timestamp": timestamp,
        "user_id": user_id,
        "operation": operation,
        "conversation_id": conversation_id,
        "details": details
    }
    
    logger.info(f"CHAT_OPERATION: {log_data}")


def log_tool_call(
    user_id: str,
    tool_name: str,
    arguments: Dict[str, Any],
    result: Any,
    conversation_id: int = None
):
    """
    Log tool calls made by the AI agent
    """
    timestamp = datetime.utcnow().isoformat()
    
    log_data = {
        "timestamp": timestamp,
        "user_id": user_id,
        "conversation_id": conversation_id,
        "tool_name": tool_name,
        "arguments": arguments,
        "result": result
    }
    
    logger.info(f"TOOL_CALL: {log_data}")


def log_error(error: Exception, context: str = ""):
    """
    Log errors with context
    """
    logger.error(f"ERROR in {context}: {str(error)}", exc_info=True)