// frontend/components/TaskForm.tsx
// Form component for creating and editing tasks

import React, { useState } from 'react';
import { CreateTaskData, UpdateTaskData } from '../types/task';
import { taskApi } from '../lib/api';

interface TaskFormProps {
  userId: string;
  taskId?: number; // If provided, we're editing; if not, we're creating
  initialData?: CreateTaskData | UpdateTaskData; // Initial data for editing
  onSuccess?: () => void; // Callback when task is successfully created/updated
  onCancel?: () => void; // Callback when user cancels the form
}

const TaskForm: React.FC<TaskFormProps> = ({ userId, taskId, initialData, onSuccess, onCancel }) => {
  const [title, setTitle] = useState(initialData?.title || '');
  const [description, setDescription] = useState(initialData?.description || '');
  const [dueDate, setDueDate] = useState(initialData?.due_date || '');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError(null);

    try {
      if (taskId) {
        // Update existing task
        const result = await taskApi.updateTask(userId, taskId, { title, description, due_date: dueDate });
        if (result.error) {
          setError(result.error);
        } else {
          onSuccess?.();
        }
      } else {
        // Create new task
        const result = await taskApi.createTask(userId, { title, description, due_date: dueDate });
        if (result.error) {
          setError(result.error);
        } else {
          // Reset form after successful creation
          setTitle('');
          setDescription('');
          setDueDate('');
          onSuccess?.();
        }
      }
    } catch (err) {
      setError('An unexpected error occurred');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="bg-slate-800 p-6 rounded-lg shadow-lg border border-slate-700">
      <h2 className="text-xl font-semibold mb-4 text-slate-100">
        {taskId ? 'Edit Task' : 'Create New Task'}
      </h2>

      {error && (
        <div className="mb-4 p-3 bg-red-900/50 text-red-200 rounded border border-red-700">
          {error}
        </div>
      )}

      <div className="mb-4">
        <label htmlFor="title" className="block text-slate-300 font-medium mb-2">
          Title *
        </label>
        <input
          type="text"
          id="title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
          minLength={1}
          maxLength={200}
          className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 text-slate-100"
          placeholder="Enter task title (1-200 characters)"
        />
      </div>

      <div className="mb-4">
        <label htmlFor="description" className="block text-slate-300 font-medium mb-2">
          Description
        </label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          maxLength={1000}
          rows={3}
          className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 text-slate-100"
          placeholder="Enter task description (optional, max 1000 characters)"
        />
      </div>

      <div className="mb-4">
        <label htmlFor="dueDate" className="block text-slate-300 font-medium mb-2">
          Due Date (optional)
        </label>
        <input
          type="datetime-local"
          id="dueDate"
          value={dueDate}
          onChange={(e) => setDueDate(e.target.value)}
          className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 text-slate-100"
        />
      </div>

      <div className="flex items-center justify-between">
        <div>
          {onCancel && (
            <button
              type="button"
              onClick={onCancel}
              className="px-4 py-2 text-slate-400 hover:text-slate-200"
            >
              Cancel
            </button>
          )}
        </div>

        <div className="flex space-x-2">
          <button
            type="submit"
            disabled={loading}
            className={`px-4 py-2 rounded-md text-white ${
              loading ? 'bg-blue-500/50' : 'bg-blue-600 hover:bg-blue-700'
            }`}
          >
            {loading ? 'Saving...' : taskId ? 'Update Task' : 'Create Task'}
          </button>
        </div>
      </div>
    </form>
  );
};

export default TaskForm;