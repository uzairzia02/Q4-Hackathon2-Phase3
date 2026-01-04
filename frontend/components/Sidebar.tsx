// frontend/components/Sidebar.tsx
// Sidebar component with navigation

import React from 'react';
import Link from 'next/link';
import { useAuth } from '../contexts/auth';

const Sidebar: React.FC = () => {
  const { state } = useAuth();

  return (
    <div className="w-64 bg-gray-800 text-white min-h-screen">
      <div className="p-4">
        <h1 className="text-xl font-bold mb-6">hackathon-todo</h1>
        <nav>
          <ul className="space-y-2">
            <li>
              <Link 
                href="/" 
                className="block py-2 px-4 rounded hover:bg-gray-700 transition-colors"
              >
                Home
              </Link>
            </li>
            {state.user && (
              <li>
                <Link 
                  href="/tasks" 
                  className="block py-2 px-4 rounded hover:bg-gray-700 transition-colors"
                >
                  My Tasks
                </Link>
              </li>
            )}
            <li>
              <Link 
                href="/about" 
                className="block py-2 px-4 rounded hover:bg-gray-700 transition-colors"
              >
                About
              </Link>
            </li>
          </ul>
        </nav>
      </div>
      
      {state.user && (
        <div className="p-4 mt-auto absolute bottom-0 w-64 bg-gray-800">
          <div className="text-sm text-gray-300">
            <p>Signed in as</p>
            <p className="font-medium truncate">{state.user.email}</p>
          </div>
        </div>
      )}
    </div>
  );
};

export default Sidebar;