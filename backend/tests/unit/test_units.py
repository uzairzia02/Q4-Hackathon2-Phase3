"""
Unit tests for the AI Chatbot with MCP Tools Integration
"""
import pytest
from unittest.mock import Mock, patch
from sqlmodel import Session
from backend.mcp_server import MCPServer
from backend.agents.chat_agent import ChatAgent
from backend.services.conversation_service import create_conversation, get_conversation_by_id
from backend.services.message_service import create_message


def test_mcp_server_initialization():
    """
    Test that MCP server initializes with all required tools
    """
    mcp_server = MCPServer()
    
    expected_tools = ["add_task", "list_tasks", "complete_task", "delete_task", "update_task"]
    for tool in expected_tools:
        assert tool in mcp_server.tools


def test_intelligent_tool_selection():
    """
    Test that the intelligent tool selection works correctly
    """
    mcp_server = MCPServer()
    
    # Test add_task selection
    assert mcp_server.intelligent_tool_selection("Add a new task") == "add_task"
    assert mcp_server.intelligent_tool_selection("Create a task") == "add_task"
    
    # Test list_tasks selection
    assert mcp_server.intelligent_tool_selection("Show my tasks") == "list_tasks"
    assert mcp_server.intelligent_tool_selection("List all tasks") == "list_tasks"
    
    # Test complete_task selection
    assert mcp_server.intelligent_tool_selection("Complete the task") == "complete_task"
    assert mcp_server.intelligent_tool_selection("Mark as done") == "complete_task"
    
    # Test delete_task selection
    assert mcp_server.intelligent_tool_selection("Delete the task") == "delete_task"
    assert mcp_server.intelligent_tool_selection("Remove this task") == "delete_task"
    
    # Test update_task selection
    assert mcp_server.intelligent_tool_selection("Update the task") == "update_task"
    assert mcp_server.intelligent_tool_selection("Change the task") == "update_task"
    
    # Test default selection
    assert mcp_server.intelligent_tool_selection("Hello") == "list_tasks"


def test_tool_argument_validation():
    """
    Test that tool argument validation works correctly
    """
    mcp_server = MCPServer()
    
    # Test valid arguments
    assert mcp_server.validate_tool_arguments("add_task", user_id="test", title="test") == True
    assert mcp_server.validate_tool_arguments("list_tasks", user_id="test") == True
    assert mcp_server.validate_tool_arguments("complete_task", user_id="test", task_id=1) == True
    
    # Test invalid arguments
    assert mcp_server.validate_tool_arguments("add_task", user_id="test") == False  # Missing title
    assert mcp_server.validate_tool_arguments("list_tasks") == False  # Missing user_id
    assert mcp_server.validate_tool_arguments("nonexistent_tool", user_id="test") == False


def test_chat_agent_initialization():
    """
    Test that the chat agent initializes correctly
    """
    agent = ChatAgent()
    
    # Check that the agent has tools defined
    assert len(agent.tools) > 0
    assert any(tool["function"]["name"] == "add_task" for tool in agent.tools)


def test_conversation_service_functions(session: Mock):
    """
    Test conversation service functions
    """
    user_id = "test_user_123"
    
    # Test conversation creation
    conversation = create_conversation(session=session, user_id=user_id)
    assert conversation.user_id == user_id
    
    # Test getting conversation by ID
    retrieved_conversation = get_conversation_by_id(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id
    )
    assert retrieved_conversation is not None
    assert retrieved_conversation.id == conversation.id


def test_message_service_functions(session: Mock):
    """
    Test message service functions
    """
    user_id = "test_user_456"
    
    # Create a conversation first
    conversation = create_conversation(session=session, user_id=user_id)
    
    # Test message creation
    message = create_message(
        session=session,
        conversation_id=conversation.id,
        user_id=user_id,
        role="user",
        content="Test message"
    )
    
    assert message.user_id == user_id
    assert message.role == "user"
    assert message.content == "Test message"
    assert message.conversation_id == conversation.id