// frontend/components/TaskItem.tsx
// Component to display a single task with edit/delete functionality

import React, { useState } from 'react';
import { Task, UpdateTaskData } from '../types/task';
import { taskApi } from '../lib/api';

interface TaskItemProps {
  task: Task;
  userId: string;
  onTaskUpdate: () => void; // Callback to refresh the task list after update
  onTaskDelete: () => void; // Callback to refresh the task list after delete
}

const TaskItem: React.FC<TaskItemProps> = ({ task, userId, onTaskUpdate, onTaskDelete }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [isDeleting, setIsDeleting] = useState(false);
  const [editData, setEditData] = useState<UpdateTaskData>({
    title: task.title,
    description: task.description || '',
    due_date: task.due_date || '',
    completed: task.completed,
  });
  const [error, setError] = useState<string | null>(null);

  const handleToggleCompletion = async () => {
    try {
      await taskApi.toggleTaskCompletion(userId, task.id, !task.completed);
      onTaskUpdate();
    } catch (err) {
      setError('Failed to update task completion status');
      console.error(err);
    }
  };

  const handleEdit = () => {
    setIsEditing(true);
    setError(null);
  };

  const handleSave = async () => {
    try {
      await taskApi.updateTask(userId, task.id, editData);
      setIsEditing(false);
      onTaskUpdate();
    } catch (err) {
      setError('Failed to update task');
      console.error(err);
    }
  };

  const handleCancel = () => {
    setIsEditing(false);
    setEditData({
      title: task.title,
      description: task.description || '',
      completed: task.completed,
    });
    setError(null);
  };

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      setIsDeleting(true);
      try {
        await taskApi.deleteTask(userId, task.id);
        onTaskDelete();
      } catch (err) {
        setError('Failed to delete task');
        setIsDeleting(false);
        console.error(err);
      }
    }
  };

  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <li className="p-4 bg-slate-800 rounded-lg border border-slate-700 transition-colors">
      {isEditing ? (
        <div className="space-y-3">
          {error && (
            <div className="p-2 bg-red-900/50 text-red-200 rounded text-sm border border-red-700">
              {error}
            </div>
          )}

          <input
            type="text"
            value={editData.title}
            onChange={(e) => setEditData({ ...editData, title: e.target.value })}
            className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 text-slate-100"
            maxLength={200}
          />

          <textarea
            value={editData.description}
            onChange={(e) => setEditData({ ...editData, description: e.target.value })}
            className="w-full px-3 py-2 bg-slate-700 border border-slate-600 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500 text-slate-100"
            rows={2}
            maxLength={1000}
          />

          <div className="flex items-center">
            <input
              type="checkbox"
              id={`completed-${task.id}`}
              checked={editData.completed}
              onChange={(e) => setEditData({ ...editData, completed: e.target.checked })}
              className="mr-2 h-4 w-4 text-blue-500 rounded focus:ring-blue-500 bg-slate-700 border-slate-600"
            />
            <label htmlFor={`completed-${task.id}`} className="text-sm text-slate-300">
              Completed
            </label>
          </div>

          <div className="mt-2">
            <label htmlFor={`dueDate-${task.id}`} className="text-sm text-slate-300">
              Due Date:
            </label>
            <input
              type="datetime-local"
              id={`dueDate-${task.id}`}
              value={editData.due_date || ''}
              onChange={(e) => setEditData({ ...editData, due_date: e.target.value })}
              className="ml-2 w-full px-2 py-1 bg-slate-700 border border-slate-600 rounded text-sm text-slate-100"
            />
          </div>

          <div className="flex space-x-2">
            <button
              onClick={handleSave}
              disabled={!editData.title.trim()}
              className={`px-3 py-1 rounded text-white ${
                !editData.title.trim()
                  ? 'bg-gray-600 cursor-not-allowed'
                  : 'bg-green-600 hover:bg-green-700'
              }`}
            >
              Save
            </button>
            <button
              onClick={handleCancel}
              className="px-3 py-1 bg-gray-600 text-white rounded hover:bg-gray-700"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div>
          {error && (
            <div className="mb-2 p-2 bg-red-900/50 text-red-200 rounded text-sm border border-red-700">
              {error}
            </div>
          )}

          <div className="flex items-start">
            <input
              type="checkbox"
              id={`toggle-${task.id}`}
              checked={task.completed}
              onChange={handleToggleCompletion}
              className="mt-1 mr-3 h-4 w-4 text-blue-500 rounded focus:ring-blue-500 bg-slate-700 border-slate-600"
            />
            <div className="flex-1">
              <h3 className={`text-lg ${task.completed ? 'line-through text-slate-400' : 'text-slate-100'}`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`mt-1 text-slate-300 ${task.completed ? 'line-through' : ''}`}>
                  {task.description}
                </p>
              )}
              <div className="mt-2 text-xs text-slate-400">
                Created: {formatDate(task.created_at)} |
                Updated: {formatDate(task.updated_at)}
                {task.due_date && (
                  <div>Due: {formatDate(task.due_date)}</div>
                )}
                {task.completed && task.completed_at && (
                  <div>Completed: {formatDate(task.completed_at)}</div>
                )}
              </div>
            </div>
            <div className="flex space-x-2 ml-2">
              <button
                onClick={handleEdit}
                className="text-blue-400 hover:text-blue-300 text-sm"
              >
                Edit
              </button>
              <button
                onClick={handleDelete}
                disabled={isDeleting}
                className={`${
                  isDeleting ? 'text-slate-500' : 'text-red-400 hover:text-red-300'
                } text-sm`}
              >
                {isDeleting ? 'Deleting...' : 'Delete'}
              </button>
            </div>
          </div>
        </div>
      )}
    </li>
  );
};

export default TaskItem;