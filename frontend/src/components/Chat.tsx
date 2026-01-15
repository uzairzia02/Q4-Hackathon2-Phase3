// frontend/src/components/Chat.tsx
'use client';

import { useState, useRef, useEffect } from 'react';
import { chatAPI } from '../lib/api';

interface Message {
  id: string;
  content: string;
  role: 'user' | 'assistant';
  timestamp: Date;
}

export default function Chat({ userId }: { userId: string }) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<number | null>(null);
  const messagesEndRef = useRef<null | HTMLDivElement>(null);

  // Initialize conversationId from localStorage to maintain state across page refreshes
  useEffect(() => {
    const savedConversationId = localStorage.getItem(`conversationId_${userId}`);
    if (savedConversationId) {
      setConversationId(Number(savedConversationId));
    }
  }, [userId]);

  // Save conversationId to localStorage when it changes
  useEffect(() => {
    if (conversationId) {
      localStorage.setItem(`conversationId_${userId}`, conversationId.toString());
    }
  }, [conversationId, userId]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!inputValue.trim() || isLoading) return;

    // Check if token exists before making request
    const token = localStorage.getItem('auth_token');
    if (!token) {
      const errorMessage: Message = {
        id: `error-${Date.now()}`,
        content: 'No authentication token found. Please log in again.',
        role: 'assistant',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
      return;
    }

    // Add user message to UI immediately
    const userMessage: Message = {
      id: Date.now().toString(),
      content: inputValue,
      role: 'user',
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Send message to backend
      const response = await chatAPI.sendMessage(userId, inputValue, conversationId || undefined);

      // Update conversation ID if it's the first message
      if (!conversationId && response.data.conversation_id) {
        setConversationId(response.data.conversation_id);
      }

      // Add the response to the chat
      const assistantMessage: Message = {
        id: `assistant-${Date.now()}`,
        content: response.data.response,
        role: 'assistant',
        timestamp: new Date()
      };

      setMessages(prev => [...prev, assistantMessage]);

      // Check if there were tool calls (indicating multi-step operations)
      if (response.data.tool_calls && response.data.tool_calls.length > 0) {
        // Add a visual indicator for multi-step operations
        const toolCallMessage: Message = {
          id: `multi-step-indicator-${Date.now()}`,
          content: `Performed ${response.data.tool_calls.length} operation(s)`,
          role: 'assistant', // Using assistant role for simplicity
          timestamp: new Date()
        };
        setMessages(prev => [...prev, toolCallMessage]);
      }
    } catch (error: any) {
      console.error('Error sending message:', error);

      // Determine user-friendly error message based on error type
      let userMessage = 'Sorry, I encountered an error processing your request. Please try again.';
      if (error.response?.status === 429) {
        userMessage = 'You have reached the rate limit. Please wait before sending another message.';
      } else if (error.response?.status === 401) {
        userMessage = 'Your session has expired. Please log in again.';
      } else if (error.response?.status === 500) {
        userMessage = 'The server encountered an error. Please try again later.';
      } else if (error.message?.includes('network')) {
        userMessage = 'Network error. Please check your connection and try again.';
      }

      // Add error message to chat
      const errorMessage: Message = {
        id: `error-${Date.now()}`,
        content: userMessage,
        role: 'assistant',
        timestamp: new Date()
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full max-w-4xl mx-auto">
      {/* Chat messages container with fixed height and scrollbar */}
      <div className="flex-1 overflow-hidden flex flex-col">
        <div
          className="overflow-y-auto p-4 space-y-4 flex-1"
          style={{ maxHeight: 'calc(100vh - 300px)', minHeight: 0 }}
        >
          <div className="space-y-4 pb-4">
            {messages.map((msg) => (
              <div
                key={msg.id}
                className={`p-4 rounded-lg max-w-[80%] ${
                  msg.role === 'user'
                    ? 'bg-blue-100 ml-auto rounded-br-none'
                    : 'bg-gray-100 mr-auto rounded-bl-none'
                }`}
              >
                <div className="font-medium text-sm mb-1">
                  {msg.role === 'user' ? 'You' : 'Assistant'}
                </div>
                <div className="text-gray-800">{msg.content}</div>
              </div>
            ))}
            {isLoading && (
              <div className="p-4 bg-gray-100 mr-auto rounded-lg rounded-bl-none">
                <div className="font-medium text-sm mb-1">Assistant</div>
                <div className="text-gray-800">Thinking...</div>
              </div>
            )}
            <div ref={messagesEndRef} />
          </div>
        </div>
      </div>

      <form onSubmit={handleSubmit} className="p-4 border-t">
        <div className="flex gap-2">
          <input
            type="text"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            placeholder="Type your message here..."
            className="flex-1 p-3 border rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            disabled={isLoading}
          />
          <button
            type="submit"
            disabled={isLoading || !inputValue.trim()}
            className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2"
          >
            Send
          </button>
        </div>
      </form>
    </div>
  );
}