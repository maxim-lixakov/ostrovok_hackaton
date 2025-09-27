import React from 'react'

type Props = React.InputHTMLAttributes<HTMLInputElement> & {
  label?: string
  error?: string
}

export const Input: React.FC<Props> = ({
  label,
  error,
  className = '',
  ...rest
}) => (
  <label className="block">
    {label && (
      <span className="mb-2 block text-sm font-medium text-text-primary">
        {label}
      </span>
    )}
    <input
      className={[
        'w-full px-4 py-3 text-sm border border-gray-200 rounded-xl',
        'bg-white text-text-primary placeholder-text-muted',
        'focus:outline-none focus:ring-2 focus:ring-brand focus:border-transparent',
        'transition-all duration-200',
        error ? 'border-red-300 focus:ring-red-500' : '',
        className
      ].join(' ')}
      {...rest}
    />
    {error && (
      <span className="mt-1 block text-sm text-red-600 flex items-center">
        <svg className="w-4 h-4 mr-1" fill="currentColor" viewBox="0 0 20 20">
          <path fillRule="evenodd" d="M18 10a8 8 0 11-16 0 8 8 0 0116 0zm-7 4a1 1 0 11-2 0 1 1 0 012 0zm-1-9a1 1 0 00-1 1v4a1 1 0 102 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
        </svg>
        {error}
      </span>
    )}
  </label>
)
