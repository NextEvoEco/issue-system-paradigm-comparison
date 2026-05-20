/**
 * Button Component
 *
 * Trace ID: CODE-FE-COMP-BUTTON-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004
 */

import { ButtonHTMLAttributes, forwardRef } from 'react';

/**
 * Button variant types
 */
export type ButtonVariant = 'primary' | 'secondary' | 'danger';

/**
 * Button props
 */
export interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: ButtonVariant;
  isLoading?: boolean;
}

/**
 * Button styles for variants
 */
const variantStyles: Record<ButtonVariant, string> = {
  primary: 'bg-blue-600 hover:bg-blue-700 text-white',
  secondary: 'bg-gray-200 hover:bg-gray-300 text-gray-800',
  danger: 'bg-red-600 hover:bg-red-700 text-white'
};

/**
 * Reusable button component
 * Trace: CL-FE-COMMON-001
 */
export const Button = forwardRef<HTMLButtonElement, ButtonProps>(
  ({ variant = 'primary', isLoading = false, disabled, className = '', children, ...props }, ref) => {
    const baseStyle = 'px-4 py-2 rounded font-medium transition-colors duration-200 disabled:opacity-50 disabled:cursor-not-allowed';
    const variantStyle = variantStyles[variant];

    return (
      <button
        ref={ref}
        className={`${baseStyle} ${variantStyle} ${className}`}
        disabled={disabled || isLoading}
        {...props}
      >
        {isLoading ? 'Loading...' : children}
      </button>
    );
  }
);

Button.displayName = 'Button';
