from sqlmodel import Session
from typing import Dict, Any, List, Optional
from models import Conversation, Message
from services.conversation_service import (
    create_conversation, get_conversation_by_id, get_conversation_messages, add_message_to_conversation
)
from services.message_service import create_message
from mcp_server import mcp_server
from agents.cohere_chat_agent import CohereChatAgent
from config import settings
from utils.error_handlers import validation_error


class ChatService:
    """
    Service to handle chat interactions and manage the conversation flow
    """

    def __init__(self):
        try:
            self.agent = CohereChatAgent()
        except (ValueError, TypeError) as e:
            print(f"CohereChatAgent initialization error: {str(e)}")
            # Set agent to None to handle gracefully
            self.agent = None

    def process_message(
        self,
        *,
        session: Session,
        user_id: str,
        message: str,
        conversation_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Process a user message and return the AI response
        """
        # Get or create conversation
        if conversation_id:
            conversation = get_conversation_by_id(
                session=session,
                conversation_id=conversation_id,
                user_id=user_id
            )
            if not conversation:
                # If the conversation doesn't belong to the user, create a new one
                conversation = create_conversation(session=session, user_id=user_id)
                conversation_id = conversation.id
        else:
            # Create a new conversation
            conversation = create_conversation(session=session, user_id=user_id)
            conversation_id = conversation.id

        # Store the user's message in the database
        user_message = add_message_to_conversation(
            session=session,
            conversation_id=conversation_id,
            user_id=user_id,
            role="user",
            content=message
        )

        # Check if the agent is available
        if self.agent is None:
            # Fallback response when agent is not available
            response = "I'm sorry, but I'm currently unable to process your request. The AI service may not be properly configured."
            tool_calls = []
        else:
            try:
                # Get conversation history for context
                conversation_history = get_conversation_messages(
                    session=session,
                    conversation_id=conversation_id,
                    user_id=user_id
                )

                # Build message array for the agent
                messages_for_agent = []
                for msg in conversation_history:
                    messages_for_agent.append({
                        "role": msg.role,
                        "content": msg.content
                    })

                # Manage conversation context to optimize token usage
                messages_for_agent = self.agent.manage_conversation_context(
                    messages=messages_for_agent,
                    max_context_length=settings.MAX_CONTEXT_MESSAGES
                )

                # Run the agent to get response and tool calls
                response, tool_calls = self.agent.run(
                    session=session,
                    messages=messages_for_agent,
                    user_message=message,
                    user_id=user_id
                )

                # Process any tool calls that were made
                # Note: The agent has already executed the tools and stored results in tool_calls,
                # so we don't need to re-execute them here
                if tool_calls:
                    # Just verify that each tool call has a result
                    for tool_call in tool_calls:
                        if isinstance(tool_call, dict) and 'name' in tool_call and 'arguments' in tool_call:
                            # If there's no result, execute the tool
                            if 'result' not in tool_call:
                                tool_name = tool_call['name']
                                tool_args = tool_call['arguments']

                                # Execute the tool via the MCP server
                                try:
                                    result = mcp_server.execute_tool(
                                        session=session,
                                        tool_name=tool_name,
                                        **tool_args
                                    )

                                    # Update the tool call with the result
                                    tool_call['result'] = result
                                except Exception as e:
                                    # Handle tool execution errors
                                    tool_call['result'] = {
                                        "error": str(e),
                                        "function": tool_name
                                    }
            except Exception as e:
                # Handle any runtime errors in the agent
                print(f"Error running agent: {str(e)}")
                response = "I'm sorry, but I'm currently unable to process your request. The AI service may not be properly configured."
                tool_calls = []

        # Store the assistant's response in the database
        assistant_message = add_message_to_conversation(
            session=session,
            conversation_id=conversation_id,
            user_id=user_id,
            role="assistant",
            content=response
        )

        # Return the response with conversation ID and tool calls
        return {
            "conversation_id": conversation_id,
            "response": response,
            "tool_calls": tool_calls
        }


# Global chat service instance
chat_service = ChatService()