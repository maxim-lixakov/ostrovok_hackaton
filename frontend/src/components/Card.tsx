import React from 'react'

type CardProps = React.PropsWithChildren<{
  className?: string
  variant?: 'default' | 'elevated' | 'outlined'
  padding?: 'sm' | 'md' | 'lg'
  onClick?: () => void
}>

export const Card: React.FC<CardProps> = ({
  className = '',
  variant = 'default',
  padding = 'md',
  onClick,
  children
}) => {
  const baseClasses = 'bg-white rounded-2xl transition-all duration-200'
  
  const variantClasses = {
    default: 'shadow-ostrovok border border-gray-100',
    elevated: 'shadow-ostrovok-lg border border-gray-100',
    outlined: 'border-2 border-gray-200 shadow-sm'
  }
  
  const paddingClasses = {
    sm: 'p-4',
    md: 'p-6',
    lg: 'p-8'
  }
  
  return (
    <div
      className={[
        baseClasses,
        variantClasses[variant],
        paddingClasses[padding],
        className
      ].join(' ')}
      onClick={onClick}
    >
      {children}
    </div>
  )
}
