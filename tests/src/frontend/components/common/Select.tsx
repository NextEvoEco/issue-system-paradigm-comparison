/**
 * Select Component
 *
 * Trace ID: CODE-FE-COMP-SELECT-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004
 */

import { SelectHTMLAttributes, forwardRef } from 'react';

/**
 * Select props
 */
export interface SelectProps extends SelectHTMLAttributes<HTMLSelectElement> {
  label?: string;
  error?: string;
  options: Array<{ value: string; label: string }>;
}

/**
 * Reusable select component with label and error display
 * Trace: CL-FE-COMMON-002
 */
export const Select = forwardRef<HTMLSelectElement, SelectProps>(
  ({ label, error, className = '', id, options, ...props }, ref) => {
    const baseStyle = 'w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500';
    const errorStyle = error ? 'border-red-500' : 'border-gray-300';

    return (
      <div className="w-full">
        {label && (
          <label htmlFor={id} className="block text-sm font-medium text-gray-700 mb-1">
            {label}
          </label>
        )}
        <select
          ref={ref}
          id={id}
          className={`${baseStyle} ${errorStyle} ${className}`}
          {...props}
        >
          {options.map(option => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>
        {error && (
          <p className="mt-1 text-sm text-red-600">{error}</p>
        )}
      </div>
    );
  }
);

Select.displayName = 'Select';
