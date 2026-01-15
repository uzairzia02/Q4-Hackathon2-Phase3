// frontend/components/Header.tsx
// Header component with navigation

import React, { useEffect, useState } from 'react';
import Link from 'next/link';
import { useRouter } from 'next/router';
import { useAuth } from '../contexts/auth';
import ThemeToggle from './ThemeToggle';

const Header: React.FC = () => {
  const { state, logout } = useAuth();
  const router = useRouter();
  const [showWelcome, setShowWelcome] = useState(false);
  const [welcomeTimer, setWelcomeTimer] = useState<NodeJS.Timeout | null>(null);

  // Show welcome message when user logs in and redirect after delay
  useEffect(() => {
    if (state.user && router.pathname !== '/tasks' && router.pathname !== '/chat') {
      setShowWelcome(true);

      // Set timer to redirect to tasks page after 5-7 seconds
      const timer = setTimeout(() => {
        setShowWelcome(false);
        router.push('/tasks');
      }, 6000); // 6 seconds delay

      setWelcomeTimer(timer);

      // Cleanup timer if component unmounts
      return () => {
        if (timer) {
          clearTimeout(timer);
        }
      };
    } else {
      // Clear welcome message if user navigates away
      setShowWelcome(false);
      if (welcomeTimer) {
        clearTimeout(welcomeTimer);
        setWelcomeTimer(null);
      }
    }
  }, [state.user, router.pathname]);

  return (
    <header className="bg-white dark:bg-gray-800 shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex items-center">
            <Link href="/" className="flex-shrink-0 flex items-center">
              <span className="text-xl font-bold text-blue-600 dark:text-blue-400">hackathon-todo</span>
            </Link>
            <nav className="ml-6 flex space-x-4">
              <Link
                href="/"
                className="text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 px-3 py-2 rounded-md text-sm font-medium"
              >
                Home
              </Link>
              {state.user && (
                <>
                  <Link
                    href="/tasks"
                    className="text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 px-3 py-2 rounded-md text-sm font-medium"
                  >
                    My Tasks
                  </Link>
                  <Link
                    href="/chat"
                    className="text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 px-3 py-2 rounded-md text-sm font-medium"
                  >
                    Chat
                  </Link>
                </>
              )}
              <Link
                href="/about"
                className="text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-700 px-3 py-2 rounded-md text-sm font-medium"
              >
                About
              </Link>
            </nav>
          </div>
          <div className="flex items-center">
            {showWelcome && state.user ? (
              <div className="flex items-center">
                <span className="text-green-400 font-semibold mr-4">
                  Welcome, {state.user.name || state.user.email}! Redirecting to your tasks...
                </span>
              </div>
            ) : state.user ? (
              <div className="flex items-center">
                <span className="text-gray-300 mr-4">Welcome, {state.user.name || state.user.email}</span>
                <button
                  onClick={logout}
                  className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-md text-sm font-medium"
                >
                  Logout
                </button>
              </div>
            ) : (
              <div className="flex space-x-2">
                <Link
                  href="/login"
                  className="text-gray-300 hover:bg-gray-700 px-3 py-2 rounded-md text-sm font-medium"
                >
                  Login
                </Link>
                <Link
                  href="/register"
                  className="bg-blue-600 hover:bg-blue-700 text-white px-3 py-2 rounded-md text-sm font-medium"
                >
                  Register
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;