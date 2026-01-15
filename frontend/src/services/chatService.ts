// frontend/src/services/chatService.ts
import { apiClient } from '../lib/api';

interface ChatRequest {
  conversation_id?: number;
  message: string;
}

interface ChatResponse {
  conversation_id: number;
  response: string;
  tool_calls: Array<{
    name: string;
    arguments: Record<string, any>;
    result: Record<string, any>;
  }>;
}

export const chatService = {
  sendMessage: async (
    userId: string,
    message: string,
    conversationId?: number
  ): Promise<ChatResponse> => {
    try {
      const payload: ChatRequest = { message };
      if (conversationId !== undefined) {
        payload.conversation_id = conversationId;
      }

      const response = await apiClient.post<ChatResponse>(`/api/${userId}/chat`, payload);
      return response.data;
    } catch (error) {
      console.error('Error sending message:', error);
      throw error;
    }
  },

  getConversationHistory: async (
    userId: string,
    conversationId: number
  ): Promise<any> => {
    try {
      const response = await apiClient.get(`/api/${userId}/conversations/${conversationId}`);
      return response.data;
    } catch (error) {
      console.error('Error fetching conversation history:', error);
      throw error;
    }
  }
};