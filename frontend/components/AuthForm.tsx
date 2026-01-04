// frontend/components/AuthForm.tsx
// Authentication form component for login and registration

import React, { useState } from 'react';
import { useRouter } from 'next/router';
import { useAuth } from '../contexts/auth';
import Input from './Input';
import Button from './Button';
import Alert from './Alert';

interface AuthFormProps {
  mode: 'login' | 'register';
}

const AuthForm: React.FC<AuthFormProps> = ({ mode }) => {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [name, setName] = useState(''); // Only used for registration
  const [loading, setLoading] = useState(false);

  const { login, register, state } = useAuth();
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);

    try {
      if (mode === 'login') {
        await login(email, password);
        // After successful login, the Header component will show the welcome message
        // and automatically redirect to tasks page
      } else {
        await register(email, password, name);
        // After successful registration, redirect to login
        router.push('/login');
      }
    } catch (error) {
      console.error('Authentication error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-md w-full space-y-8">
      <div>
        <h2 className="mt-6 text-center text-3xl font-extrabold text-slate-100">
          {mode === 'login' ? 'Sign in to your account' : 'Create a new account'}
        </h2>
      </div>

      <div className="bg-slate-800 p-8 rounded-lg shadow-lg border border-slate-700">
        {state.error && (
          <Alert type="error" onClose={() => {}}>
            {state.error}
          </Alert>
        )}

        <form className="mt-8 space-y-6" onSubmit={handleSubmit}>
          {mode === 'register' && (
            <Input
              label="Full Name"
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              required
              placeholder="John Doe"
            />
          )}

          <Input
            label="Email Address"
            type="email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
            placeholder="name@example.com"
          />

          <Input
            label="Password"
            type="password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
            minLength={8}
            placeholder="At least 8 characters"
          />

          <div>
            <Button
              type="submit"
              disabled={loading}
              className="w-full"
            >
              {loading ? (
                <span className="flex items-center justify-center">
                  <span className="ml-2">
                    {mode === 'login' ? 'Signing in...' : 'Creating account...'}
                  </span>
                </span>
              ) : (
                <span>{mode === 'login' ? 'Sign in' : 'Create account'}</span>
              )}
            </Button>
          </div>
        </form>

        <div className="mt-4 text-center">
          <p className="text-sm text-slate-400">
            {mode === 'login'
              ? "Don't have an account? "
              : "Already have an account? "}
            <a
              href={mode === 'login' ? '/register' : '/login'}
              className="font-medium text-blue-400 hover:text-blue-300"
            >
              {mode === 'login' ? 'Register here' : 'Sign in here'}
            </a>
          </p>
        </div>
      </div>
    </div>
  );
};

export default AuthForm;