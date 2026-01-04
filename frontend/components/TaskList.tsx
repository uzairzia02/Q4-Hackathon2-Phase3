// frontend/components/TaskList.tsx
// Component to display a list of tasks

import React, { useState, useEffect } from 'react';
import { Task } from '../types/task';
import { taskApi } from '../lib/api';
import TaskItem from './TaskItem';

interface TaskListProps {
  userId: string;
  statusFilter?: 'all' | 'pending' | 'completed';
  sort?: 'created' | 'title';
}

const TaskList: React.FC<TaskListProps> = ({ userId, statusFilter = 'all', sort = 'created' }) => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Load tasks when component mounts or filters change
  useEffect(() => {
    loadTasks();
  }, [userId, statusFilter, sort]);

  const loadTasks = async () => {
    setLoading(true);
    setError(null);
    
    try {
      const result = await taskApi.getTasks(userId, statusFilter, sort);
      if (result.error) {
        setError(result.error);
      } else if (result.data) {
        setTasks(result.data);
      }
    } catch (err) {
      setError('Failed to load tasks');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return <div className="text-center py-4">Loading tasks...</div>;
  }

  if (error) {
    return (
      <div className="p-4 bg-red-900/50 text-red-200 rounded border border-red-700">
        Error: {error}
      </div>
    );
  }

  return (
    <div className="bg-slate-800 rounded-lg shadow-lg border border-slate-700 overflow-hidden">
      <div className="p-4 border-b border-slate-700">
        <h2 className="text-lg font-semibold text-slate-100">
          {statusFilter === 'all'
            ? 'All Tasks'
            : statusFilter === 'pending'
              ? 'Pending Tasks'
              : 'Completed Tasks'}
        </h2>
        <p className="text-slate-400 text-sm">
          Showing {tasks.length} {tasks.length === 1 ? 'task' : 'tasks'}
        </p>
      </div>

      {tasks.length === 0 ? (
        <div className="p-8 text-center text-slate-500">
          {statusFilter === 'completed'
            ? 'No completed tasks yet.'
            : statusFilter === 'pending'
              ? 'No pending tasks. Great job!'
              : 'No tasks yet. Add your first task!'}
        </div>
      ) : (
        <ul className="divide-y divide-slate-700">
          {tasks.map((task) => (
            <TaskItem
              key={task.id}
              task={task}
              userId={userId}
              onTaskUpdate={loadTasks} // Reload tasks after update
              onTaskDelete={loadTasks} // Reload tasks after delete
            />
          ))}
        </ul>
      )}
    </div>
  );
};

export default TaskList;