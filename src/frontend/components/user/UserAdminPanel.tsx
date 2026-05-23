/**
 * User Administration Panel Component
 *
 * Administrative panel component for user account management operations.
 * Provides controls for account status activation/deactivation and user deletion.
 *
 * Trace IDs:
 * - CL-FE-USER-005, FL-FE-016
 * - FR-USER-006, FR-USER-007, UI-USER-002
 * - SDS-DES-PRES-004, SDS-FLW-004
 * - CAS-MOD-PRES-004, CAS-INT-API-003
 * - DC-USER-005
 */

import React, { useState } from 'react';
import { UserProfile } from '../../services/user.service';

interface UserAdminPanelProps {
  user: UserProfile;
  onStatusUpdate: (userId: number, statusData: { status: 'active' | 'inactive' }) => Promise<void>;
  onUserDelete: (userId: number, hardDelete: boolean) => Promise<void>;
  currentUserId: number;
}

/**
 * User Admin Panel Component
 *
 * Provides administrative controls for user account management.
 *
 * Trace: CL-FE-USER-005, FL-FE-016, FR-USER-006, FR-USER-007
 */
const UserAdminPanel: React.FC<UserAdminPanelProps> = ({
  user,
  onStatusUpdate,
  onUserDelete,
  currentUserId
}) => {
  const [showDeleteConfirm, setShowDeleteConfirm] = useState(false);
  const [isProcessing, setIsProcessing] = useState(false);
  const [message, setMessage] = useState<{ type: 'success' | 'error'; text: string } | null>(null);

  /**
   * Handle account status change
   */
  const handleStatusChange = async (newStatus: 'active' | 'inactive') => {
    setIsProcessing(true);
    setMessage(null);

    try {
      await onStatusUpdate(user.id, { status: newStatus });
      setMessage({
        type: 'success',
        text: `User account ${newStatus === 'active' ? 'activated' : 'deactivated'} successfully`
      });
      setTimeout(() => setMessage(null), 3000);
    } catch (error: any) {
      setMessage({
        type: 'error',
        text: error.response?.data?.error?.message || 'Failed to update account status'
      });
      setTimeout(() => setMessage(null), 5000);
    } finally {
      setIsProcessing(false);
    }
  };

  /**
   * Handle user deletion
   */
  const handleDelete = async (hardDelete: boolean = false) => {
    setIsProcessing(true);
    setShowDeleteConfirm(false);
    setMessage(null);

    try {
      await onUserDelete(user.id, hardDelete);
      setMessage({
        type: 'success',
        text: `User account ${hardDelete ? 'permanently deleted' : 'deleted'} successfully`
      });
      setTimeout(() => setMessage(null), 3000);
    } catch (error: any) {
      setMessage({
        type: 'error',
        text: error.response?.data?.error?.message || 'Failed to delete user account'
      });
      setTimeout(() => setMessage(null), 5000);
    } finally {
      setIsProcessing(false);
    }
  };

  // Prevent self-deletion or self-status-change
  const isCurrentUser = user.id === currentUserId;

  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <h3 className="text-lg font-bold mb-4">Account Administration</h3>

      {message && (
        <div className={`mb-4 p-3 rounded ${
          message.type === 'success'
            ? 'bg-green-100 border border-green-400 text-green-700'
            : 'bg-red-100 border border-red-400 text-red-700'
        }`}>
          {message.text}
        </div>
      )}

      {/* Account Status Controls */}
      <div className="mb-6">
        <h4 className="text-sm font-medium text-gray-700 mb-2">Account Status</h4>
        <div className="flex items-center space-x-2">
          <span className={`px-3 py-1 rounded-full text-xs font-medium ${
            user.status === 'active'
              ? 'bg-green-100 text-green-800'
              : 'bg-red-100 text-red-800'
          }`}>
            {user.status === 'active' ? 'Active' : 'Inactive'}
          </span>

          {!isCurrentUser && (
            <div className="flex space-x-2">
              {user.status === 'active' ? (
                <button
                  onClick={() => handleStatusChange('inactive')}
                  disabled={isProcessing}
                  className="px-3 py-1 text-sm border border-red-300 rounded-md text-red-700 hover:bg-red-50 focus:outline-none focus:ring-2 focus:ring-red-500 disabled:opacity-50"
                >
                  Deactivate
                </button>
              ) : (
                <button
                  onClick={() => handleStatusChange('active')}
                  disabled={isProcessing}
                  className="px-3 py-1 text-sm border border-green-300 rounded-md text-green-700 hover:bg-green-50 focus:outline-none focus:ring-2 focus:ring-green-500 disabled:opacity-50"
                >
                  Activate
                </button>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Account Deletion Controls */}
      <div className="border-t pt-4">
        <h4 className="text-sm font-medium text-gray-700 mb-2">Account Deletion</h4>

        {isCurrentUser ? (
          <p className="text-sm text-gray-500 italic">
            You cannot delete your own account through this panel.
          </p>
        ) : (
          <div className="space-y-2">
            <button
              onClick={() => setShowDeleteConfirm(true)}
              disabled={isProcessing}
              className="px-4 py-2 text-sm border border-orange-300 rounded-md text-orange-700 hover:bg-orange-50 focus:outline-none focus:ring-2 focus:ring-orange-500 disabled:opacity-50"
            >
              Delete Account
            </button>

            {showDeleteConfirm && (
              <div className="mt-4 p-4 bg-orange-50 border-l-4 border-orange-400 rounded">
                <p className="text-sm text-orange-700 mb-3">
                  <strong>Confirm Deletion:</strong> This action cannot be undone.
                  Choose between soft delete (preserves data) and hard delete (permanent removal).
                </p>
                <div className="flex space-x-2">
                  <button
                    onClick={() => handleDelete(false)}
                    disabled={isProcessing}
                    className="px-3 py-1 text-sm border border-orange-500 rounded-md text-orange-700 hover:bg-orange-100 focus:outline-none focus:ring-2 focus:ring-orange-500 disabled:opacity-50"
                  >
                    Soft Delete
                  </button>
                  <button
                    onClick={() => handleDelete(true)}
                    disabled={isProcessing}
                    className="px-3 py-1 text-sm border border-red-500 rounded-md text-red-700 hover:bg-red-100 focus:outline-none focus:ring-2 focus:ring-red-500 disabled:opacity-50"
                  >
                    Hard Delete
                  </button>
                  <button
                    onClick={() => setShowDeleteConfirm(false)}
                    disabled={isProcessing}
                    className="px-3 py-1 text-sm border border-gray-300 rounded-md text-gray-700 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-gray-500 disabled:opacity-50"
                  >
                    Cancel
                  </button>
                </div>
              </div>
            )}
          </div>
        )}
      </div>

      {/* Account Information */}
      <div className="border-t pt-4 mt-4">
        <h4 className="text-sm font-medium text-gray-700 mb-2">Account Information</h4>
        <dl className="grid grid-cols-2 gap-2 text-sm">
          <div className="text-gray-500">User ID:</div>
          <div className="font-mono">{user.id}</div>

          <div className="text-gray-500">Username:</div>
          <div>{user.username}</div>

          <div className="text-gray-500">Email:</div>
          <div>{user.email || 'Not provided'}</div>

          <div className="text-gray-500">Status:</div>
          <div>{user.status}</div>

          <div className="text-gray-500">Active:</div>
          <div>{user.is_active ? 'Yes' : 'No'}</div>

          <div className="text-gray-500">Deleted:</div>
          <div>{user.is_deleted ? 'Yes' : 'No'}</div>

          <div className="text-gray-500">Created:</div>
          <div>{new Date(user.created_at).toLocaleDateString()}</div>
        </dl>
      </div>
    </div>
  );
};

export default UserAdminPanel;