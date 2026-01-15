"""
Test script to verify that the agent is working properly with the Gemini API
"""
import asyncio
from agents.chat_agent import ChatAgent
from sqlmodel import Session
from typing import Dict, List


def test_agent():
    print("Initializing ChatAgent...")
    agent = ChatAgent()
    
    if agent.agent is None:
        print("❌ Agent failed to initialize. Check your GEMINI_API_KEY in the .env file.")
        return
    
    print("✅ Agent initialized successfully")
    
    # Mock session (we'll pass None since our tools don't require a real session for this test)
    mock_session = None
    
    # Test messages
    test_messages: List[Dict[str, str]] = [
        {"role": "user", "content": "Hello, can you help me manage my tasks?"}
    ]
    
    print("\nRunning test message through agent...")
    try:
        response, tool_calls = agent.run(
            session=mock_session,
            messages=test_messages,
            user_message="What can you help me with?"
        )
        
        print(f"✅ Agent response: {response}")
        print(f"Tool calls made: {tool_calls}")
        
        print("\n🎉 Agent is working properly with the Gemini API!")
        
    except Exception as e:
        print(f"❌ Error running agent: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_agent()