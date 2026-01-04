// frontend/components/TaskSorter.tsx
// Component for sorting tasks

import React from 'react';

interface TaskSorterProps {
  currentSort: 'created' | 'title';
  onSortChange: (sort: 'created' | 'title') => void;
}

const TaskSorter: React.FC<TaskSorterProps> = ({ currentSort, onSortChange }) => {
  const sortOptions = [
    { id: 'created', label: 'Newest First' },
    { id: 'title', label: 'Title A-Z' },
  ];

  return (
    <div className="flex space-x-2 mb-4">
      <span className="text-slate-300 self-center">Sort by:</span>
      {sortOptions.map((option) => (
        <button
          key={option.id}
          type="button"
          onClick={() => onSortChange(option.id as 'created' | 'title')}
          className={`px-4 py-2 rounded-md ${
            currentSort === option.id
              ? 'bg-blue-600 text-white'
              : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
          }`}
        >
          {option.label}
        </button>
      ))}
    </div>
  );
};

export default TaskSorter;