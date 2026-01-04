// frontend/lib/api.ts
// Centralized API client for the hackathon-todo application

import { Task } from '../types/task';

// Base API URL from environment
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Define the shape of our API responses
interface ApiResponse<T> {
  data?: T;
  error?: string;
}

/**
 * Get the JWT token from wherever it's stored in your app
 * This is a placeholder - implement according to your auth system
 */
const getAuthToken = (): string | null => {
  // In a real app, you'd get this from your auth context, cookies, or local storage
  if (typeof window !== 'undefined') {
    return localStorage.getItem('auth-token');
  }
  return null;
};

/**
 * Make an authenticated API request
 */
const makeRequest = async <T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<ApiResponse<T>> => {
  try {
    const token = getAuthToken();
    
    const headers = {
      'Content-Type': 'application/json',
      ...(token && { 'Authorization': `Bearer ${token}` }),
      ...options.headers,
    };

    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      // Handle different status codes
      if (response.status === 401) {
        // Unauthorized - possibly redirect to login
        console.error('Unauthorized access - redirecting to login');
        // In a real app, you might want to redirect to login page
        // router.push('/login');
      } else if (response.status === 403) {
        // Forbidden - user doesn't have permission
        console.error('Forbidden access');
      } else if (response.status === 404) {
        // Not found
        console.error('Resource not found');
      } else {
        // Other error
        console.error(`API error: ${response.status}`);
      }

      const errorData = await response.json();
      return { error: errorData.detail || 'API request failed' };
    }

    const data = await response.json();
    return { data };
  } catch (error) {
    console.error('Network error:', error);
    return { error: 'Network error occurred' };
  }
};

/**
 * Authentication API functions
 */
export const authApi = {
  /**
   * Register a new user
   */
  register: async (email: string, password: string, name: string) => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/auth/register`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password, name }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        return { error: errorData.detail || 'Registration failed' };
      }

      const data = await response.json();
      // Store the token in localStorage
      if (typeof window !== 'undefined') {
        localStorage.setItem('auth-token', data.access_token);
      }
      return { data };
    } catch (error) {
      console.error('Registration error:', error);
      return { error: 'Network error occurred during registration' };
    }
  },

  /**
   * Login a user
   */
  login: async (email: string, password: string) => {
    try {
      const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email, password }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        return { error: errorData.detail || 'Login failed' };
      }

      const data = await response.json();
      // Store the token in localStorage
      if (typeof window !== 'undefined') {
        localStorage.setItem('auth-token', data.access_token);
      }
      return { data };
    } catch (error) {
      console.error('Login error:', error);
      return { error: 'Network error occurred during login' };
    }
  },
};

/**
 * Task API functions
 */
export const taskApi = {
  /**
   * Get all tasks for a user
   */
  getTasks: async (userId: string, status?: 'all' | 'pending' | 'completed', sort?: 'created' | 'title'): Promise<ApiResponse<Task[]>> => {
    let url = `/api/${userId}/tasks`;
    const params = new URLSearchParams();
    
    if (status) params.append('status', status);
    if (sort) params.append('sort', sort);
    
    if (params.toString()) {
      url += `?${params.toString()}`;
    }
    
    return makeRequest<Task[]>(url);
  },

  /**
   * Create a new task
   */
  createTask: async (userId: string, taskData: CreateTaskData): Promise<ApiResponse<Task>> => {
    return makeRequest<Task>(`/api/${userId}/tasks`, {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  },

  /**
   * Get a specific task
   */
  getTask: async (userId: string, taskId: number): Promise<ApiResponse<Task>> => {
    return makeRequest<Task>(`/api/${userId}/tasks/${taskId}`);
  },

  /**
   * Update a task
   */
  updateTask: async (userId: string, taskId: number, taskData: UpdateTaskData): Promise<ApiResponse<Task>> => {
    return makeRequest<Task>(`/api/${userId}/tasks/${taskId}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  },

  /**
   * Delete a task
   */
  deleteTask: async (userId: string, taskId: number): Promise<ApiResponse<void>> => {
    return makeRequest<void>(`/api/${userId}/tasks/${taskId}`, {
      method: 'DELETE',
    });
  },

  /**
   * Toggle task completion status
   */
  toggleTaskCompletion: async (userId: string, taskId: number, completed: boolean): Promise<ApiResponse<Task>> => {
    return makeRequest<Task>(`/api/${userId}/tasks/${taskId}/complete`, {
      method: 'PATCH',
      body: JSON.stringify({ completed }),
    });
  },
};