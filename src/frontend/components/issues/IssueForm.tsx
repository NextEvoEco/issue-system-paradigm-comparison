/**
 * Issue Form Component
 *
 * Trace ID: CODE-FE-COMP-ISSUE-FORM-001
 * SDS Trace: SDS-DES-FE-002
 * CAS Trace: CAS-AC-004, CAS-DC-004
 */

import { useState, useEffect, FormEvent } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { useIssueContext } from '../../store/issueSlice';
import { Input } from '../common/Input';
import { Select } from '../common/Select';
import { Button } from '../common/Button';
import type { IssueStatus, IssuePriority } from '../../types/issue.types';

/**
 * Issue form props
 */
export interface IssueFormProps {
  mode?: 'create' | 'edit';
}

/**
 * Issue form component for creating and editing issues
 * Trace: CL-FE-ISSUE-004, TEST-E2E-003, TEST-E2E-005
 */
export function IssueForm({ mode = 'create' }: IssueFormProps): React.JSX.Element | null {
  const navigate = useNavigate();
  const { id } = useParams<{ id: string }>();
  const { state: issueState, fetchIssue, createIssue, updateIssue } = useIssueContext();

  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [status, setStatus] = useState<IssueStatus>('Open');
  const [priority, setPriority] = useState<IssuePriority>('Medium');
  const [errors, setErrors] = useState<{ title?: string }>({});
  const [isLoading, setIsLoading] = useState(false);
  const [submitError, setSubmitError] = useState('');

  const isEdit = mode === 'edit';
  const issueId = id ? parseInt(id) : null;

  // Fetch issue data for edit mode
  useEffect(() => {
    if (isEdit && issueId) {
      fetchIssue(issueId);
    }
  }, [isEdit, issueId, fetchIssue]);

  // Populate form when issue data is loaded
  useEffect(() => {
    if (isEdit && issueState.selectedIssue) {
      const issue = issueState.selectedIssue;
      setTitle(issue.title);
      setDescription(issue.description || '');
      setStatus(issue.status);
      setPriority(issue.priority);
    }
  }, [isEdit, issueState.selectedIssue]);

  const statusOptions: Array<{ value: IssueStatus; label: string }> = [
    { value: 'Open', label: 'Open' },
    { value: 'In Progress', label: 'In Progress' },
    { value: 'Done', label: 'Done' }
  ];

  const priorityOptions: Array<{ value: IssuePriority; label: string }> = [
    { value: 'Low', label: 'Low' },
    { value: 'Medium', label: 'Medium' },
    { value: 'High', label: 'High' }
  ];

  const validate = (): boolean => {
    const newErrors: typeof errors = {};

    if (!title || title.trim() === '') {
      newErrors.title = 'Title is required';
    } else if (title.length > 200) {
      newErrors.title = 'Title must be at most 200 characters';
    }

    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e: FormEvent): Promise<void> => {
    e.preventDefault();

    if (!validate()) return;

    setIsLoading(true);
    setSubmitError('');

    try {
      const data = {
        title: title.trim(),
        description: description.trim() || null,
        status,
        priority
      };

      if (isEdit && issueId) {
        await updateIssue(issueId, data);
      } else {
        const newIssue = await createIssue(data);
        // Navigate to the new issue
        navigate(`/issues/${newIssue.id}`, { replace: true });
        return;
      }

      navigate(`/issues/${issueId}`, { replace: true });
    } catch (error: any) {
      setSubmitError(error.message || 'Failed to save issue');
    } finally {
      setIsLoading(false);
    }
  };

  if (isEdit && issueState.loading) {
    return (
      <div className="flex justify-center items-center py-8">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
      </div>
    );
  }

  return (
    <div className="max-w-2xl mx-auto">
      <div className="mb-4">
        <button
          onClick={() => navigate(-1)}
          className="text-blue-600 hover:underline"
        >
          ← Back
        </button>
      </div>

      <div className="bg-white border border-gray-200 rounded-lg p-6">
        <h2 className="text-2xl font-bold mb-6">
          {isEdit ? 'Edit Issue' : 'Create New Issue'}
        </h2>

        {submitError && (
          <div className="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded mb-4">
            {submitError}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <Input
            id="issue-title"
            name="title"
            label="Title"
            type="text"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            error={errors.title}
            disabled={isLoading}
            required
          />

          <div>
            <label htmlFor="issue-description" className="block text-sm font-medium text-gray-700 mb-1">
              Description
            </label>
            <textarea
              id="issue-description"
              name="description"
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              disabled={isLoading}
              rows={4}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <Select
            id="issue-status"
            name="status"
            label="Status"
            value={status}
            onChange={(e) => setStatus(e.target.value as IssueStatus)}
            options={statusOptions}
            disabled={isLoading}
          />

          <Select
            id="issue-priority"
            name="priority"
            label="Priority"
            value={priority}
            onChange={(e) => setPriority(e.target.value as IssuePriority)}
            options={priorityOptions}
            disabled={isLoading}
          />

          <div className="flex gap-2 pt-4">
            <Button
              type="submit"
              isLoading={isLoading}
              disabled={isLoading}
            >
              {isEdit ? 'Update Issue' : 'Create Issue'}
            </Button>
            <Button
              type="button"
              variant="secondary"
              onClick={() => navigate(-1)}
              disabled={isLoading}
            >
              Cancel
            </Button>
          </div>
        </form>
      </div>
    </div>
  );
}
