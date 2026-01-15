"""
Cohere-based Chat Agent for hackathon-todo Phase III AI Chatbot

This module implements a chat agent using Cohere API instead of Gemini,
while maintaining all task functionalities and user identification.
"""
import cohere
from typing import Dict, Any, List, Tuple
from mcp_server import mcp_server
from config import settings
import json
from models import User
from sqlmodel import select


class CohereChatAgent:
    """
    AI agent that uses Cohere API to process natural language and execute tools
    """

    def __init__(self):
        try:
            # Get the Cohere API key from settings
            cohere_api_key = settings.COHERE_API_KEY

            # Check if the API key is present; if not, raise an error
            if not cohere_api_key or cohere_api_key == "your-cohere-api-key":
                print("COHERE_API_KEY is not properly set. Please ensure it is defined in your .env file with a valid key.")
                self.client = None  # Set to None to handle gracefully
                return

            # Initialize the Cohere client
            self.client = cohere.Client(cohere_api_key)
        except Exception as e:
            print(f"Error initializing Cohere client: {str(e)}")
            self.client = None  # Set to None to handle gracefully

        # Define the tools available to the agent
        self.tools = [
            {
                "name": "add_task",
                "description": "Add a new task for the user",
                "parameter_definitions": {
                    "user_id": {"type": "string", "description": "The user's ID", "required": True},
                    "title": {"type": "string", "description": "The title of the task", "required": True},
                    "description": {"type": "string", "description": "Optional description of the task", "required": False}
                }
            },
            {
                "name": "list_tasks",
                "description": "List tasks for the user",
                "parameter_definitions": {
                    "user_id": {"type": "string", "description": "The user's ID", "required": True},
                    "status": {"type": "string", "description": "Filter tasks by status", "required": False, "enum": ["all", "pending", "completed"]}
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed",
                "parameter_definitions": {
                    "user_id": {"type": "string", "description": "The user's ID", "required": True},
                    "task_id": {"type": "integer", "description": "The ID of the task to complete", "required": True}
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task",
                "parameter_definitions": {
                    "user_id": {"type": "string", "description": "The user's ID", "required": True},
                    "task_id": {"type": "integer", "description": "The ID of the task to delete", "required": True}
                }
            },
            {
                "name": "update_task_tool",
                "description": "Update a task",
                "parameter_definitions": {
                    "user_id": {"type": "string", "description": "The user's ID", "required": True},
                    "task_id": {"type": "integer", "description": "The ID of the task to update", "required": True},
                    "title": {"type": "string", "description": "The new title of the task", "required": False},
                    "description": {"type": "string", "description": "The new description of the task", "required": False}
                }
            }
        ]

    def run(self, session, messages: List[Dict[str, str]], user_message: str, user_id: str = None) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Run the agent with the given messages and return response and tool calls
        """
        # Check if client is initialized
        if self.client is None:
            # Provide a mock response when API key is not configured
            mock_response = "Hello! I'm the AI assistant. The chat service is running, but the AI model is not properly configured. Please set up your COHERE_API_KEY in the .env file to enable full AI functionality. You can still interact with tasks and other features."
            return mock_response, []

        try:
            # Format the conversation history for Cohere
            chat_history = []
            for msg in messages:
                role = "USER" if msg["role"] == "user" else "CHATBOT"
                chat_history.append({
                    "user_name": role,
                    "text": msg["content"]
                })

            # Add user identification information to the message for all task-related operations
            # Get user details from the database to include in the context
            user_details = session.exec(select(User).where(User.id == user_id)).first()

            if user_details:
                user_info = f"The user is logged in as {user_details.name or user_details.email} with user ID {user_id}. "
                user_message = user_info + user_message
            else:
                # Even if we can't get user details, at least provide the user ID
                user_info = f"The user ID is {user_id}. "
                user_message = user_info + user_message

            # Call Cohere's chat endpoint with tool support
            response = self.client.chat(
                message=user_message,
                chat_history=chat_history,
                tools=self.tools,
                model="command-r-plus-08-2024"
            )

            # Check if the model wants to call any functions
            tool_calls = []
            final_response = response.text if hasattr(response, 'text') else str(response)
            any_tools_executed = False

            if hasattr(response, 'tool_calls') and response.tool_calls:
                for tool_call in response.tool_calls:
                    function_name = tool_call.name
                    function_args = tool_call.parameters

                    # Ensure user_id is passed to the tool if not already present
                    if 'user_id' not in function_args and user_id:
                        function_args['user_id'] = user_id

                    # Execute the tool
                    try:
                        result = mcp_server.execute_tool(session=session, tool_name=function_name, **function_args)
                        tool_calls.append({
                            "name": function_name,
                            "arguments": function_args,
                            "result": result
                        })

                        # Add the function result to the chat for follow-up
                        chat_history.append({
                            "user_name": "CHATBOT",
                            "text": f"Function {function_name} returned: {json.dumps(result)}"
                        })
                        any_tools_executed = True
                    except Exception as e:
                        # Handle tool execution errors
                        error_result = {
                            "error": str(e),
                            "function": function_name
                        }
                        tool_calls.append({
                            "name": function_name,
                            "arguments": function_args,
                            "result": error_result
                        })

                        # Add error to the chat history
                        chat_history.append({
                            "user_name": "CHATBOT",
                            "text": f"Function {function_name} error: {str(e)}"
                        })
                        any_tools_executed = True

                # If any tools were executed, make a follow-up call to get a natural language response
                if any_tools_executed:
                    try:
                        followup_response = self.client.chat(
                            message="Based on the tool results in the conversation history, please provide a clear, natural language response to the user's original request. Acknowledge successful operations like task creation, updates, or deletions.",
                            chat_history=chat_history,
                            tools=[],  # Don't provide tools in follow-up to avoid re-execution
                            model="command-r-plus-08-2024"
                        )
                        final_response = followup_response.text if hasattr(followup_response, 'text') else str(followup_response)
                    except Exception as e:
                        # If follow-up call fails, create a default success acknowledgment
                        print(f"Follow-up call failed: {str(e)}")
                        successful_operations = []
                        for tool_call in tool_calls:
                            if 'error' not in tool_call['result']:
                                op = tool_call['name'].replace('_', ' ')
                                if 'add_task' in tool_call['name']:
                                    if isinstance(tool_call['result'], dict) and 'title' in tool_call['result']:
                                        successful_operations.append(f"added task '{tool_call['result']['title']}'")
                                    else:
                                        successful_operations.append("added a task")
                                elif 'delete_task' in tool_call['name']:
                                    successful_operations.append("deleted a task")
                                elif 'complete_task' in tool_call['name']:
                                    successful_operations.append("completed a task")
                                elif 'update_task' in tool_call['name']:
                                    successful_operations.append("updated a task")
                                elif 'list_tasks' in tool_call['name']:
                                    successful_operations.append("retrieved your tasks")

                        if successful_operations:
                            operations_str = ", ".join(successful_operations)
                            final_response = f"Operation(s) completed successfully: {operations_str}. How else can I assist you?"
                        else:
                            final_response = "I processed your request successfully. How else can I assist you?"

            # If the user asked about their account, ensure the response mentions it
            if any(keyword in user_message.lower() for keyword in ["who am i", "my account", "logged in", "username", "email", "account"]):
                user_details = session.exec(select(User).where(User.id == user_id)).first()

                if user_details and user_details.name:
                    final_response = f"You are currently logged in as {user_details.name} ({user_details.email}). " + final_response
                elif user_details and user_details.email:
                    final_response = f"You are currently logged in with email {user_details.email}. " + final_response
                else:
                    final_response = f"You are currently logged in with user ID {user_id}. " + final_response

            return final_response, tool_calls

        except Exception as e:
            # Handle API errors gracefully
            print(f"Error in CohereChatAgent.run: {str(e)}")
            import traceback
            print(f"Full traceback: {traceback.format_exc()}")
            # Return a fallback response
            fallback_response = f"I'm sorry, but I'm currently unable to process your request. The AI service may not be properly configured. Error: {str(e)[:100]}..."
            return fallback_response, []

    def manage_conversation_context(self, messages: List[Dict[str, str]], max_context_length: int = 50) -> List[Dict[str, str]]:
        """
        Manage conversation context by limiting the number of messages to maintain
        optimal context for the AI agent
        """
        if len(messages) <= max_context_length:
            return messages

        # Keep the first message (context starter) and the most recent messages
        first_messages = messages[:1]  # Keep the first message
        recent_messages = messages[-(max_context_length-1):]  # Keep recent messages

        return first_messages + recent_messages

    def requires_confirmation(self, tool_name: str) -> bool:
        """
        Determine if a tool requires user confirmation before execution
        """
        destructive_tools = ["delete_task", "complete_task", "update_task_tool"]
        return tool_name in destructive_tools

    def chain_tools_if_needed(self, session, messages: List[Dict[str, str]], user_message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Chain tools together when needed, e.g., list tasks before deleting a specific one
        """
        # For now, we'll just return the normal processing
        # Cohere handles tool chaining automatically based on the model's reasoning
        return self.run(session, messages, user_message)

    def handle_ambiguous_request(self, user_message: str, available_tasks: list = None) -> str:
        """
        Handle requests that are ambiguous and require clarification
        """
        # Check if the request is ambiguous
        if self.is_ambiguous_request(user_message, available_tasks):
            # Return a clarification request
            return "Could you please clarify which task you're referring to? I found multiple tasks that might match your request."
        return None

    def is_ambiguous_request(self, user_message: str, available_tasks: list = None) -> bool:
        """
        Determine if a request is ambiguous
        """
        user_lower = user_message.lower()

        # Check for ambiguous phrases
        ambiguous_indicators = [
            "the first task", "that task", "the task", "a task",
            "one task", "another task", "the other task"
        ]

        for indicator in ambiguous_indicators:
            if indicator in user_lower:
                # If we have available tasks and the request is vague, it's ambiguous
                if available_tasks and len(available_tasks) > 1:
                    return True
                # If we don't have context but the language is vague, it's likely ambiguous
                elif not available_tasks:
                    return True

        return False