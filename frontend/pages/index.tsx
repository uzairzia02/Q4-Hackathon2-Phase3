// pages/index.tsx
import React, { useEffect } from 'react';
import Head from 'next/head';
import Header from '../components/Header';
import Footer from '../components/Footer';
import { useAuth } from '../contexts/auth';
import Link from 'next/link';
import { useRouter } from 'next/router';

const Home: React.FC = () => {
  const { state } = useAuth();
  const router = useRouter();

  // Redirect to tasks page if user is already logged in
  useEffect(() => {
    if (state.user) {
      router.push('/tasks');
    }
  }, [state.user, router]);

  return (
    <div className="min-h-screen flex flex-col bg-slate-900">
      <Head>
        <title>hackathon-todo - Home</title>
        <meta name="description" content="A modern todo application" />
      </Head>

      <Header />

      <main className="flex-grow bg-slate-900">
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="bg-slate-800 rounded-lg shadow-xl p-6 border border-slate-700">
              <h1 className="text-3xl font-bold text-slate-100 mb-4">Welcome to hackathon-todo</h1>

              <p className="text-lg text-slate-300 mb-6">
                A modern, multi-user todo application with authentication and task management.
              </p>

              {!state.user ? (
                <div className="flex space-x-4">
                  <Link href="/login" className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded">
                    Login
                  </Link>
                  <Link href="/register" className="bg-gray-600 hover:bg-gray-700 text-white font-bold py-2 px-4 rounded">
                    Register
                  </Link>
                </div>
              ) : (
                <div>
                  <p className="text-slate-300 mb-4">
                    Redirecting to your tasks...
                  </p>
                </div>
              )}
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default Home;