import axios, { AxiosResponse } from 'axios';

// Define the types for our API responses
interface ChatResponse {
  conversation_id: number;
  response: string;
  tool_calls: Array<{
    name: string;
    arguments: Record<string, any>;
    result: Record<string, any>;
  }>;
}

interface Message {
  role: 'user' | 'assistant';
  content: string;
}

// Create an axios instance with base configuration
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  timeout: 80000, // Increased from 30s to 80s to accommodate AI API calls
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add a request interceptor to include the JWT token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('auth_token'); // or however you store the JWT
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// API functions
export const chatAPI = {
  // Send a message to the chat endpoint
  sendMessage: async (
    userId: string,
    message: string,
    conversationId?: number
  ): Promise<AxiosResponse<ChatResponse>> => {
    const payload: { conversation_id?: number; message: string } = { message };
    if (conversationId !== undefined) {
      payload.conversation_id = conversationId;
    }

    return apiClient.post<ChatResponse>(`/api/${userId}/chat`, payload);
  },

  // Get conversation history
  getConversationHistory: async (
    userId: string,
    conversationId: number
  ): Promise<AxiosResponse<any>> => {
    return apiClient.get(`/api/${userId}/conversations/${conversationId}`);
  },
};

export default apiClient;