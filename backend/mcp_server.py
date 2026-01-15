from openai import OpenAI
import httpx
from typing import Dict, Any, List
from config import settings
from mcp.tools import add_task as add_task_tool, list_tasks as list_tasks_tool, complete_task as complete_task_tool, delete_task as delete_task_tool, update_task_tool as update_task_mcp_tool
from services.task_service import get_tasks, create_task, update_task, delete_task, toggle_task_completion, get_task_by_id
from sqlmodel import Session
import json


class MCPServer:
    """
    MCP (Model Context Protocol) server that registers and manages tools
    for the AI agent to use.
    """

    def __init__(self):
        self.tools = {}
        self._client = None  # Initialize client lazily
        self.register_default_tools()

    @property
    def client(self):
        if self._client is None:
            self._client = OpenAI(
                api_key=settings.OPENAI_API_KEY,
                http_client=httpx.Client()
            )
        return self._client

    def register_tool(self, name: str, func):
        """
        Register a tool with the MCP server
        """
        self.tools[name] = func

    def register_default_tools(self):
        """
        Register the default tools required for the todo application
        """
        self.register_tool("add_task", self.add_task)
        self.register_tool("list_tasks", self.list_tasks)
        self.register_tool("complete_task", self.complete_task)
        self.register_tool("delete_task", self.delete_task)
        self.register_tool("update_task", self.update_task)

    def intelligent_tool_selection(self, user_request: str, available_tasks: list = None) -> str:
        """
        Select the appropriate tool based on the user's natural language request
        """
        user_request_lower = user_request.lower()

        # Determine which tool to use based on keywords in the request
        if any(keyword in user_request_lower for keyword in ["add", "create", "new", "make"]):
            return "add_task"
        elif any(keyword in user_request_lower for keyword in ["list", "show", "display", "all", "tasks"]):
            return "list_tasks"
        elif any(keyword in user_request_lower for keyword in ["complete", "done", "finish", "mark"]):
            return "complete_task"
        elif any(keyword in user_request_lower for keyword in ["delete", "remove", "cancel"]):
            return "delete_task"
        elif any(keyword in user_request_lower for keyword in ["update", "change", "modify", "edit"]):
            return "update_task"
        else:
            # Default to list_tasks if uncertain
            return "list_tasks"

    def validate_tool_arguments(self, tool_name: str, **kwargs) -> bool:
        """
        Validate the arguments for a specific tool
        """
        required_params = {
            "add_task": ["user_id", "title"],
            "list_tasks": ["user_id"],
            "complete_task": ["user_id", "task_id"],
            "delete_task": ["user_id", "task_id"],
            "update_task": ["user_id", "task_id"]
        }

        if tool_name not in required_params:
            return False

        for param in required_params[tool_name]:
            if param not in kwargs:
                return False

        return True

    def add_task(self, session: Session, user_id: str, title: str, description: str = None) -> Dict[str, Any]:
        """
        Add a new task for the user
        """
        try:
            # Use the new MCP tool function
            result = add_task_tool(session=session, user_id=user_id, title=title, description=description)
            # Convert to the expected format for backward compatibility
            return {
                "id": result["task_id"],
                "user_id": user_id,
                "title": result["title"],
                "description": description,
                "completed": result["status"] == "completed"
            }
        except Exception as e:
            raise e

    def list_tasks(self, session: Session, user_id: str, status: str = "all") -> List[Dict[str, Any]]:
        """
        List tasks for the user with optional status filter
        """
        try:
            # Use the new MCP tool function
            tasks = list_tasks_tool(session=session, user_id=user_id, status=status)
            # Convert to the expected format for backward compatibility
            result = []
            for task in tasks:
                # Need to fetch full task details for the response
                full_tasks = get_tasks(session=session, user_id=user_id, status=status)
                for full_task in full_tasks:
                    if full_task.id == task["task_id"]:
                        result.append({
                            "id": full_task.id,
                            "user_id": full_task.user_id,
                            "title": full_task.title,
                            "description": full_task.description,
                            "completed": full_task.completed
                        })
                        break
            return result
        except Exception as e:
            raise e

    def complete_task(self, session: Session, user_id: str, task_id: int) -> Dict[str, Any]:
        """
        Mark a task as completed
        """
        try:
            # Use the new MCP tool function
            result = complete_task_tool(session=session, user_id=user_id, task_id=task_id)
            # Need to fetch the full task details for the response
            task = get_task_by_id(session=session, task_id=task_id, user_id=user_id)
            return {
                "id": task.id,
                "user_id": task.user_id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            }
        except Exception as e:
            raise e

    def delete_task(self, session: Session, user_id: str, task_id: int) -> bool:
        """
        Delete a task
        """
        try:
            # Use the new MCP tool function
            result = delete_task_tool(session=session, user_id=user_id, task_id=task_id)
            return result["status"] == "deleted"
        except Exception as e:
            raise e

    def update_task(self, session: Session, user_id: str, task_id: int, title: str = None, description: str = None) -> Dict[str, Any]:
        """
        Update a task
        """
        try:
            # Use the new MCP tool function
            result = update_task_mcp_tool(session=session, user_id=user_id, task_id=task_id, title=title, description=description)
            # Need to fetch the full task details for the response
            task = get_task_by_id(session=session, task_id=task_id, user_id=user_id)
            return {
                "id": task.id,
                "user_id": task.user_id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            }
        except Exception as e:
            raise e

    def execute_tool(self, session: Session, tool_name: str, **kwargs) -> Any:
        """
        Execute a registered tool with the given arguments
        """
        if tool_name not in self.tools:
            raise ValueError(f"Tool {tool_name} not found")

        # Validate tool arguments
        if not self.validate_tool_arguments(tool_name, **kwargs):
            raise ValueError(f"Missing required arguments for tool {tool_name}")

        # Add session to the arguments
        kwargs['session'] = session

        # Execute the tool
        return self.tools[tool_name](**kwargs)


# Global MCP server instance
mcp_server = MCPServer()