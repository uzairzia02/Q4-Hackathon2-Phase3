// frontend/types/task.ts

export interface Task {
  id: number;
  user_id: string;
  title: string;
  description?: string;
  completed: boolean;
  due_date?: string; // ISO date string
  completed_at?: string; // ISO date string (when task was completed)
  created_at: string; // ISO date string
  updated_at: string; // ISO date string
}

export interface CreateTaskData {
  title: string;
  description?: string;
  due_date?: string; // ISO date string
}

export interface UpdateTaskData {
  title?: string;
  description?: string;
  due_date?: string; // ISO date string
  completed?: boolean;
}