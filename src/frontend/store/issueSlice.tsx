/**
 * Issue State Management
 *
 * Trace ID: CODE-FE-STATE-ISSUE-001
 * SDS Trace: SDS-DES-FE-003
 * CAS Trace: CAS-AC-004, CAS-DC-005
 * CIS Trace: DC-STATE-001
 */

import { createContext, useContext, useReducer, useCallback, ReactNode } from 'react';
import type { Issue, IssueState, IssueAction, IssueFilters } from '../types/issue.types';
import * as issueService from '../services/issue.service';

/**
 * Issue reducer
 * Trace: FN-FE-STATE-002, DC-STATE-001
 */
export function issueReducer(state: IssueState, action: IssueAction): IssueState {
  switch (action.type) {
    case 'ISSUE_SET_ISSUES':
      return {
        ...state,
        issues: action.payload,
        loading: false,
        error: null
      };

    case 'ISSUE_SET_SELECTED':
      return {
        ...state,
        selectedIssue: action.payload
      };

    case 'ISSUE_SET_LOADING':
      return {
        ...state,
        loading: action.payload
      };

    case 'ISSUE_SET_ERROR':
      return {
        ...state,
        error: action.payload,
        loading: false
      };

    case 'ISSUE_SET_FILTERS':
      return {
        ...state,
        filters: { ...state.filters, ...action.payload }
      };

    case 'ISSUE_ADD_ISSUE':
      return {
        ...state,
        issues: [...state.issues, action.payload]
      };

    case 'ISSUE_UPDATE_ISSUE':
      return {
        ...state,
        issues: state.issues.map(issue =>
          issue.id === action.payload.id
            ? { ...issue, ...action.payload.data }
            : issue
        ),
        selectedIssue: state.selectedIssue?.id === action.payload.id
          ? { ...state.selectedIssue, ...action.payload.data }
          : state.selectedIssue
      };

    case 'ISSUE_REMOVE_ISSUE':
      return {
        ...state,
        issues: state.issues.filter(issue => issue.id !== action.payload),
        selectedIssue: state.selectedIssue?.id === action.payload
          ? null
          : state.selectedIssue
      };

    default:
      return state;
  }
}

/**
 * Initial issue state
 */
const initialIssueState: IssueState = {
  issues: [],
  selectedIssue: null,
  loading: false,
  error: null,
  filters: {
    status: '',
    search: ''
  }
};

/**
 * Issue context value interface
 */
export interface IssueContextValue {
  state: IssueState;
  fetchIssues: (filters?: IssueFilters) => Promise<void>;
  fetchIssue: (id: number) => Promise<void>;
  createIssue: (data: Omit<Issue, 'id' | 'reporter_id' | 'created_at' | 'updated_at'>) => Promise<Issue>;
  updateIssue: (id: number, data: Partial<Issue>) => Promise<void>;
  deleteIssue: (id: number) => Promise<void>;
  setFilters: (filters: Partial<IssueFilters>) => void;
  clearError: () => void;
}

/**
 * Issue context
 */
export const IssueContext = createContext<IssueContextValue | null>(null);

/**
 * Issue Provider props
 */
interface IssueProviderProps {
  children: ReactNode;
}

/**
 * Issue Provider component
 * Trace: FL-FE-008
 */
export function IssueProvider({ children }: IssueProviderProps): React.JSX.Element {
  const [state, dispatch] = useReducer(issueReducer, initialIssueState);

  /**
   * Fetch issues with optional filters
   */
  const fetchIssues = useCallback(async (filters?: IssueFilters): Promise<void> => {
    dispatch({ type: 'ISSUE_SET_LOADING', payload: true });
    try {
      const response = await issueService.listIssues(filters);
      dispatch({ type: 'ISSUE_SET_ISSUES', payload: response.issues });
    } catch (error: any) {
      dispatch({ type: 'ISSUE_SET_ERROR', payload: error.message || 'Failed to fetch issues' });
    } finally {
      dispatch({ type: 'ISSUE_SET_LOADING', payload: false });
    }
  }, []);

  /**
   * Fetch a single issue
   */
  const fetchIssue = useCallback(async (id: number): Promise<void> => {
    dispatch({ type: 'ISSUE_SET_LOADING', payload: true });
    try {
      const issue = await issueService.getIssue(id);
      dispatch({ type: 'ISSUE_SET_SELECTED', payload: issue });
    } catch (error: any) {
      dispatch({ type: 'ISSUE_SET_ERROR', payload: error.message || 'Failed to fetch issue' });
    } finally {
      dispatch({ type: 'ISSUE_SET_LOADING', payload: false });
    }
  }, []);

  /**
   * Create a new issue
   */
  const createIssue = useCallback(async (
    data: Omit<Issue, 'id' | 'reporter_id' | 'created_at' | 'updated_at'>
  ): Promise<Issue> => {
    dispatch({ type: 'ISSUE_SET_LOADING', payload: true });
    try {
      const newIssue = await issueService.createIssue(data);
      dispatch({ type: 'ISSUE_ADD_ISSUE', payload: newIssue });
      dispatch({ type: 'ISSUE_SET_SELECTED', payload: newIssue });
      return newIssue;
    } catch (error: any) {
      dispatch({ type: 'ISSUE_SET_ERROR', payload: error.message || 'Failed to create issue' });
      throw error;
    } finally {
      dispatch({ type: 'ISSUE_SET_LOADING', payload: false });
    }
  }, []);

  /**
   * Update an existing issue
   */
  const updateIssue = useCallback(async (id: number, data: Partial<Issue>): Promise<void> => {
    dispatch({ type: 'ISSUE_SET_LOADING', payload: true });
    try {
      const updatedIssue = await issueService.updateIssue(id, data);
      dispatch({ type: 'ISSUE_UPDATE_ISSUE', payload: { id, data: updatedIssue } });
    } catch (error: any) {
      dispatch({ type: 'ISSUE_SET_ERROR', payload: error.message || 'Failed to update issue' });
    } finally {
      dispatch({ type: 'ISSUE_SET_LOADING', payload: false });
    }
  }, []);

  /**
   * Delete an issue
   */
  const deleteIssue = useCallback(async (id: number): Promise<void> => {
    dispatch({ type: 'ISSUE_SET_LOADING', payload: true });
    try {
      await issueService.deleteIssue(id);
      dispatch({ type: 'ISSUE_REMOVE_ISSUE', payload: id });
    } catch (error: any) {
      dispatch({ type: 'ISSUE_SET_ERROR', payload: error.message || 'Failed to delete issue' });
    } finally {
      dispatch({ type: 'ISSUE_SET_LOADING', payload: false });
    }
  }, []);

  /**
   * Set filters
   */
  const setFilters = useCallback((filters: Partial<IssueFilters>): void => {
    dispatch({ type: 'ISSUE_SET_FILTERS', payload: filters });
  }, []);

  /**
   * Clear error
   */
  const clearError = useCallback((): void => {
    dispatch({ type: 'ISSUE_SET_ERROR', payload: null });
  }, []);

  const value: IssueContextValue = {
    state,
    fetchIssues,
    fetchIssue,
    createIssue,
    updateIssue,
    deleteIssue,
    setFilters,
    clearError
  };

  return (
    <IssueContext.Provider value={value}>
      {children}
    </IssueContext.Provider>
  );
}

/**
 * Hook to use issue context
 */
export function useIssueContext(): IssueContextValue {
  const context = useContext(IssueContext);
  if (!context) {
    throw new Error('useIssueContext must be used within IssueProvider');
  }
  return context;
}
