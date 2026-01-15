// pages/chat.tsx
import React from 'react';
import Head from 'next/head';
import Header from '../components/Header';
import Footer from '../components/Footer';
import Chat from '../src/components/Chat';
import { useAuth } from '../contexts/auth';

const ChatPage: React.FC = () => {
  const { state } = useAuth();

  if (!state.user) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-900">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-slate-100 mb-4">Access Denied</h1>
          <p className="text-slate-400 mb-4">Please log in to access the chat</p>
          <a href="/login" className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded">
            Go to Login
          </a>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col bg-slate-900">
      <Head>
        <title>hackathon-todo - Chat</title>
        <meta name="description" content="Chat with the AI assistant" />
      </Head>

      <Header />

      <main className="flex-grow bg-slate-900 pt-6 pb-6">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="bg-slate-800 rounded-lg shadow-xl p-6 border border-slate-700 min-h-[70vh]">
            <h1 className="text-2xl font-bold text-slate-100 mb-4">AI Chat Assistant</h1>
            <div className="h-[calc(100vh-250px)]">
              <Chat userId={state.user.id} />
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default ChatPage;