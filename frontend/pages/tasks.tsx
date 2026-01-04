// pages/tasks.tsx
import React, { useState } from 'react';
import Head from 'next/head';
import Header from '../components/Header';
import Footer from '../components/Footer';
import TaskList from '../components/TaskList';
import TaskForm from '../components/TaskForm';
import TaskFilter from '../components/TaskFilter';
import TaskSorter from '../components/TaskSorter';
import { useAuth } from '../contexts/auth';

const Tasks: React.FC = () => {
  const { state } = useAuth();
  const [showForm, setShowForm] = useState(false);
  const [filter, setFilter] = useState<'all' | 'pending' | 'completed'>('all');
  const [sort, setSort] = useState<'created' | 'title'>('created');

  if (!state.user) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-900">
        <div className="text-center">
          <h1 className="text-2xl font-bold text-slate-100 mb-4">Access Denied</h1>
          <p className="text-slate-400 mb-4">Please log in to view your tasks</p>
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
        <title>hackathon-todo - My Tasks</title>
        <meta name="description" content="Manage your tasks" />
      </Head>

      <Header />

      <main className="flex-grow bg-slate-900">
        <div className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <div className="px-4 py-6 sm:px-0">
            <div className="bg-slate-800 rounded-lg shadow-xl p-6 border border-slate-700">
              <div className="flex justify-between items-center mb-6">
                <h1 className="text-2xl font-bold text-slate-100">My Tasks</h1>
                <button
                  onClick={() => setShowForm(!showForm)}
                  className="bg-blue-600 hover:bg-blue-700 text-white font-bold py-2 px-4 rounded"
                >
                  {showForm ? 'Cancel' : '+ Add Task'}
                </button>
              </div>

              {showForm && (
                <div className="mb-6">
                  <TaskForm 
                    userId={state.user.id} 
                    onSuccess={() => setShowForm(false)} 
                    onCancel={() => setShowForm(false)} 
                  />
                </div>
              )}

              <div className="mb-4">
                <TaskFilter currentFilter={filter} onFilterChange={setFilter} />
                <TaskSorter currentSort={sort} onSortChange={setSort} />
              </div>

              <TaskList userId={state.user.id} statusFilter={filter} sort={sort} />
            </div>
          </div>
        </div>
      </main>

      <Footer />
    </div>
  );
};

export default Tasks;