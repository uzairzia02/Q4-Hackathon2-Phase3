// frontend/contexts/auth.tsx
// Authentication context for the hackathon-todo application

import React, { createContext, useContext, useReducer, ReactNode, useEffect } from 'react';
import { authApi } from '../lib/api';

// Define the shape of our auth state
interface AuthState {
  user: any | null; // In a real app, you'd have a proper User type
  token: string | null;
  loading: boolean;
  error: string | null;
}

// Define the actions for our auth reducer
type AuthAction =
  | { type: 'LOGIN_START' }
  | { type: 'LOGIN_SUCCESS'; payload: { user: any; token: string } }
  | { type: 'LOGIN_FAILURE'; payload: string }
  | { type: 'LOGOUT' }
  | { type: 'REGISTER_START' }
  | { type: 'REGISTER_SUCCESS'; payload: { user: any; token: string } }
  | { type: 'REGISTER_FAILURE'; payload: string }
  | { type: 'SET_LOADING'; payload: boolean };

// Initial state
const initialState: AuthState = {
  user: null,
  token: null,
  loading: false,
  error: null,
};

// Auth context type
interface AuthContextType {
  state: AuthState;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  register: (email: string, password: string, name: string) => Promise<void>;
}

// Create the context
const AuthContext = createContext<AuthContextType | undefined>(undefined);

// Reducer function
const authReducer = (state: AuthState, action: AuthAction): AuthState => {
  switch (action.type) {
    case 'LOGIN_START':
    case 'REGISTER_START':
      return {
        ...state,
        loading: true,
        error: null,
      };
    case 'LOGIN_SUCCESS':
    case 'REGISTER_SUCCESS':
      // Store token in localStorage (in a real app, consider more secure storage)
      if (typeof window !== 'undefined') {
        localStorage.setItem('auth_token', action.payload.token);
      }
      return {
        ...state,
        user: action.payload.user,
        token: action.payload.token,
        loading: false,
        error: null,
      };
    case 'LOGIN_FAILURE':
    case 'REGISTER_FAILURE':
      return {
        ...state,
        loading: false,
        error: action.payload,
      };
    case 'LOGOUT':
      // Remove token from localStorage
      if (typeof window !== 'undefined') {
        localStorage.removeItem('auth_token');
      }
      return {
        ...state,
        user: null,
        token: null,
        loading: false,
        error: null,
      };
    case 'SET_LOADING':
      return {
        ...state,
        loading: action.payload,
      };
    default:
      return state;
  }
};

// Auth provider component
interface AuthProviderProps {
  children: ReactNode;
}

export const AuthProvider: React.FC<AuthProviderProps> = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState);

  // Check for existing token on initial load
  useEffect(() => {
    const token = typeof window !== 'undefined' ? localStorage.getItem('auth_token') : null;
    if (token) {
      // In a real app, you'd validate the token and get user info
      // For now, we'll just set the token
      // dispatch({ type: 'LOGIN_SUCCESS', payload: { user: null, token } });
    }
  }, []);

  // Login function
  const login = async (email: string, password: string) => {
    dispatch({ type: 'LOGIN_START' });

    try {
      const result = await authApi.login(email, password);

      if (result.error) {
        throw new Error(result.error);
      }

      // Decode the token to get user info
      if (!result.data || !result.data.access_token) {
        throw new Error('Invalid response from server');
      }
      const tokenParts = result.data.access_token.split('.');
      if (tokenParts.length !== 3) {
        throw new Error('Invalid token format');
      }
      const tokenPayload = JSON.parse(atob(tokenParts[1]));
      const user = { id: tokenPayload.sub, email, name: email.split('@')[0] };

      dispatch({
        type: 'LOGIN_SUCCESS',
        payload: { user, token: result.data.access_token }
      });
    } catch (error) {
      dispatch({
        type: 'LOGIN_FAILURE',
        payload: error.message || 'Login failed. Please check your credentials.'
      });
    }
  };

  // Logout function
  const logout = () => {
    dispatch({ type: 'LOGOUT' });
  };

  // Register function
  const register = async (email: string, password: string, name: string) => {
    dispatch({ type: 'REGISTER_START' });

    try {
      const result = await authApi.register(email, password, name);

      if (result.error) {
        throw new Error(result.error);
      }

      // Decode the token to get user info
      if (!result.data || !result.data.access_token) {
        throw new Error('Invalid response from server');
      }
      const tokenParts = result.data.access_token.split('.');
      if (tokenParts.length !== 3) {
        throw new Error('Invalid token format');
      }
      const tokenPayload = JSON.parse(atob(tokenParts[1]));
      const user = { id: tokenPayload.sub, email, name };

      dispatch({
        type: 'REGISTER_SUCCESS',
        payload: { user, token: result.data.access_token }
      });
    } catch (error) {
      dispatch({
        type: 'REGISTER_FAILURE',
        payload: error.message || 'Registration failed. Please try again.'
      });
    }
  };

  const value = {
    state,
    login,
    logout,
    register,
  };

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};

// Custom hook to use the auth context
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};