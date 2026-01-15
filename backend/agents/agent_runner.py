from typing import Dict, Any, List, Tuple
from chat_agent import ChatAgent
from sqlmodel import Session
import asyncio


class AgentRunner:
    """
    Runner to manage the execution of the chat agent
    """

    def __init__(self):
        self.agent = ChatAgent()

    def run_agent(
        self,
        *,
        session: Session,
        messages: List[Dict[str, str]],
        user_message: str
    ) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Run the agent with the given context
        """
        return self.agent.run(session=session, messages=messages, user_message=user_message)


# Global agent runner instance
agent_runner = AgentRunner()