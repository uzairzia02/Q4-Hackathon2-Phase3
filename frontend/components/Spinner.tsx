// frontend/components/Spinner.tsx
// Reusable Spinner component

import React from 'react';

interface SpinnerProps {
  size?: 'sm' | 'md' | 'lg';
  color?: 'blue' | 'gray' | 'green' | 'red' | 'yellow';
  centered?: boolean;
  label?: string;
}

const Spinner: React.FC<SpinnerProps> = ({
  size = 'md',
  color = 'blue',
  centered = false,
  label,
}) => {
  // Define size classes
  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-8 h-8',
    lg: 'w-12 h-12',
  };

  // Define border color classes
  const colorClasses = {
    blue: 'border-blue-500',
    gray: 'border-gray-500',
    green: 'border-green-500',
    red: 'border-red-500',
    yellow: 'border-yellow-500',
  };

  // Define border width classes
  const borderWidthClasses = {
    sm: 'border-2',
    md: 'border-4',
    lg: 'border-4',
  };

  const spinnerClasses = `
    ${sizeClasses[size]} 
    ${colorClasses[color]} 
    ${borderWidthClasses[size]} 
    border-t-transparent 
    rounded-full 
    animate-spin
  `;

  const containerClasses = centered 
    ? 'flex items-center justify-center' 
    : 'inline-block';

  return (
    <div className={containerClasses}>
      <div className={spinnerClasses} />
      {label && (
        <span className="ml-2 text-gray-700">{label}</span>
      )}
    </div>
  );
};

export default Spinner;