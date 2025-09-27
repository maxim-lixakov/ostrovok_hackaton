import React from 'react'

type Props = React.ButtonHTMLAttributes<HTMLButtonElement> & {
  full?: boolean
  variant?: 'primary' | 'outline' | 'ghost'
  size?: 'sm' | 'md' | 'lg'
}

export const Button: React.FC<Props> = ({
  full = false,
  variant = 'primary',
  size = 'md',
  className = '',
  children,
  ...rest
}) => {
  const baseClasses = 'inline-flex items-center justify-center font-medium transition-all duration-200 focus:outline-none focus:ring-2 focus:ring-offset-2'
  
  const variantClasses = {
    primary: 'text-brand hover:bg-brand-dark active:scale-95 shadow-ostrovok hover:shadow-ostrovok-lg focus:ring-brand',
    outline: 'border-2 border-brand text-brand bg-transparent hover:bg-brand hover:text-brand focus:ring-brand',
    ghost: 'text-brand bg-transparent hover:bg-brand/10 focus:ring-brand'
  }
  
  // Apply green background for medium and large buttons
  const getBackgroundClass = () => {
    if (size === 'lg' || size === 'md' || full) {
      return 'bg-brand' // Light green for medium/large/full buttons
    }
    return 'bg-white border border-gray-200' // White background for small buttons
  }
  
  const sizeClasses = {
    sm: 'px-4 py-2 text-sm rounded-lg',
    md: 'px-6 py-3 text-sm rounded-xl',
    lg: 'px-8 py-4 text-base rounded-xl'
  }
  
  const fullClass = full ? 'w-full' : ''
  
  return (
    <button
      className={[
        baseClasses,
        getBackgroundClass(),
        variantClasses[variant],
        sizeClasses[size],
        fullClass,
        className
      ].join(' ')}
      {...rest}
    >
      {children}
    </button>
  )
}
