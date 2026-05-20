/**
 * Debounce Hook
 * Trace ID: FN-FE-DISCOVERY-002
 */

import { useState, useEffect } from 'react';

/**
 * Custom hook for debouncing values
 * Trace ID: FN-FE-DISCOVERY-002
 * CIS: DC-UI-003
 *
 * @param value - The value to debounce
 * @param delay - The debounce delay in milliseconds (default: 500ms)
 * @returns The debounced value
 */
export const useDebounce = <T>(value: T, delay: number = 500): T => {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);

  useEffect(() => {
    // Set up timeout to update debounced value
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delay);

    // Cleanup function to clear timeout if value changes before delay expires
    return () => {
      clearTimeout(handler);
    };
  }, [value, delay]);

  return debouncedValue;
};
