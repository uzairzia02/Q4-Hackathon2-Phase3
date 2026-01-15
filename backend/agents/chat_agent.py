from google.generativeai import GenerativeModel
import google.generativeai as genai
from typing import Dict, Any, List, Tuple
from mcp_server import mcp_server
from config import settings
import json


class ChatAgent:
    """
    AI agent that uses Google Gemini API to process natural language and execute tools
    """

    def __init__(self):
        try:
            # Get the Gemini API key from settings
            gemini_api_key = settings.GEMINI_API_KEY

            # Check if the API key is present; if not, set to None to handle gracefully
            if not gemini_api_key or gemini_api_key == "your-gemini-api-key":
                print("GEMINI_API_KEY is not properly set. Please ensure it is defined in your .env file with a valid key.")
                self.model = None  # Set to None to handle gracefully
                return

            # Configure the Gemini API
            genai.configure(api_key=gemini_api_key)

            # Initialize the model with function calling capabilities
            self.model = GenerativeModel(
                model_name="gemini-1.5-flash",
                generation_config={
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "top_k": 40,
                    "max_output_tokens": 1024,
                }
            )
        except Exception as e:
            print(f"Error initializing Gemini client: {str(e)}")
            self.model = None  # Set to None to handle gracefully

        try:
            self.tools = self._define_tools()
        except Exception as e:
            print(f"Error defining tools: {str(e)}")
            self.tools = []

    def _define_tools(self):
        """
        Define the tools available to the agent
        """
        # For Gemini, we define functions that can be called
        return [
            {
                "name": "add_task",
                "description": "Add a new task for the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "title": {"type": "string", "description": "The title of the task"},
                        "description": {"type": "string", "description": "Optional description of the task"}
                    },
                    "required": ["user_id", "title"]
                }
            },
            {
                "name": "list_tasks",
                "description": "List tasks for the user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "status": {"type": "string", "enum": ["all", "pending", "completed"], "description": "Filter tasks by status"}
                    },
                    "required": ["user_id"]
                }
            },
            {
                "name": "complete_task",
                "description": "Mark a task as completed",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to complete"}
                    },
                    "required": ["user_id", "task_id"]
                }
            },
            {
                "name": "delete_task",
                "description": "Delete a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to delete"}
                    },
                    "required": ["user_id", "task_id"]
                }
            },
            {
                "name": "update_task",
                "description": "Update a task",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string", "description": "The user's ID"},
                        "task_id": {"type": "integer", "description": "The ID of the task to update"},
                        "title": {"type": "string", "description": "The new title of the task"},
                        "description": {"type": "string", "description": "The new description of the task"}
                    },
                    "required": ["user_id", "task_id"]
                }
            }
        ]

    def run(self, session, messages: List[Dict[str, str]], user_message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Run the agent with the given messages and return response and tool calls
        """
        # Check if model is initialized
        if self.model is None:
            # Provide a mock response when API key is not configured
            mock_response = "Hello! I'm the AI assistant. The chat service is running, but the AI model is not properly configured. Please set up your GEMINI_API_KEY in the .env file to enable full AI functionality. You can still interact with tasks and other features."
            return mock_response, []

        try:
            # Format the conversation history for Gemini
            contents = []
            for msg in messages:
                role = "model" if msg["role"] == "assistant" else "user"
                contents.append({
                    "role": role,
                    "parts": [msg["content"]]
                })

            # Add the current user message
            contents.append({"role": "user", "parts": [user_message]})

            # Call Gemini with tools using the correct API
            response = self.model.generate_content(
                contents,
                tools=self.tools,
                generation_config={
                    "temperature": 0.7,
                    "max_output_tokens": 1024,
                }
            )

            # Extract text and potential function calls
            text = ""
            tool_calls = []

            if hasattr(response, 'candidates') and response.candidates:
                for candidate in response.candidates:
                    if hasattr(candidate, 'content') and hasattr(candidate.content, 'parts'):
                        for part in candidate.content.parts:
                            if hasattr(part, 'text') and part.text:
                                text += part.text
                            if hasattr(part, 'function_call'):
                                fc = part.function_call
                                args = {}
                                for k, v in fc.args.items():
                                    args[k] = v
                                tool_calls.append({
                                    "name": fc.name,
                                    "arguments": args,
                                    "result": {}
                                })

            # Execute any tool calls
            for tool_call in tool_calls:
                function_name = tool_call["name"]
                function_args = tool_call["arguments"]

                try:
                    result = mcp_server.execute_tool(session=session, tool_name=function_name, **function_args)
                    tool_call["result"] = result
                except Exception as e:
                    # Handle tool execution errors
                    error_result = {
                        "error": str(e),
                        "function": function_name
                    }
                    tool_call["result"] = error_result

            # Get the final response from the model
            final_response = text.strip() or "Action processed."

            return final_response, tool_calls

        except Exception as e:
            # Handle API errors gracefully
            print(f"Error in ChatAgent.run: {str(e)}")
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
        destructive_tools = ["delete_task", "complete_task", "update_task"]
        return tool_name in destructive_tools

    def chain_tools_if_needed(self, session, messages: List[Dict[str, str]], user_message: str) -> Tuple[str, List[Dict[str, Any]]]:
        """
        Chain tools together when needed, e.g., list tasks before deleting a specific one
        """
        # For now, we'll just return the normal processing
        # Gemini handles tool chaining automatically based on the model's reasoning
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