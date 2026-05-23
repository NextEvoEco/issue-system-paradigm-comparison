/**
 * User Profile Page Component
 *
 * Page component for viewing and editing user profile information.
 * Displays user profile data and provides edit capabilities and password change option.
 *
 * Trace IDs:
 * - CL-FE-USER-001, FL-FE-012
 * - FR-USER-001, FR-USER-004, FR-USER-005, UI-USER-001
 * - SDS-DES-PRES-004, SDS-FLW-003
 * - CAS-MOD-PRES-004, CAS-INT-API-003
 * - DC-USER-002
 */

import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import userService from '../services/user.service';
import { UserProfile, UserProfileUpdate, PasswordChangeData } from '../services/user.service';
import UserForm from '../components/user/UserForm';
import ChangePasswordForm from '../components/user/ChangePasswordForm';

/**
 * User Profile Page Component
 *
 * Displays user profile with edit and password change capabilities.
 *
 * Trace: CL-FE-USER-001, FL-FE-012, FR-USER-001, FR-USER-004, FR-USER-005
 */
const UserProfilePage: React.FC = () => {
  const { userId } = useParams<{ userId: string }>();
  const navigate = useNavigate();

  const [user, setUser] = useState<UserProfile | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [showEditForm, setShowEditForm] = useState(false);
  const [showPasswordForm, setShowPasswordForm] = useState(false);

  // Load user profile on component mount
  useEffect(() => {
    loadUserProfile();
  }, [userId]);

  /**
   * Load user profile from API
   */
  const loadUserProfile = async () => {
    setLoading(true);
    setError(null);

    try {
      const userIdNum = parseInt(userId || '0');
      if (isNaN(userIdNum)) {
        throw new Error('Invalid user ID');
      }

      const userData = await userService.getUserProfile(userIdNum);
      setUser(userData);
    } catch (err: any) {
      setError(err.response?.data?.error?.message || 'Failed to load user profile');
    } finally {
      setLoading(false);
    }
  };

  /**
   * Handle profile update
   */
  const handleProfileUpdate = async (updateData: UserProfileUpdate) => {
    if (!user) return;

    const userIdNum = user.id;
    await userService.updateUserProfile(userIdNum, updateData);

    // Reload user profile to get updated data
    await loadUserProfile();
    setShowEditForm(false);
  };

  /**
   * Handle password change
   */
  const handlePasswordChange = async (passwordData: PasswordChangeData) => {
    if (!user) return;

    await userService.changePassword(user.id, passwordData);
    setShowPasswordForm(false);

    // Note: User will be logged out after password change
    // The backend terminates all sessions
    alert('Password changed successfully! You will be redirected to login.');
    navigate('/login');
  };

  // Loading state
  if (loading) {
    return (
      <div className="flex justify-center items-center h-64">
        <div className="text-gray-600">Loading user profile...</div>
      </div>
    );
  }

  // Error state
  if (error) {
    return (
      <div className="max-w-2xl mx-auto">
        <div className="bg-red-50 border-l-4 border-red-400 p-4">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-red-400" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-red-700">{error}</p>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // No user data
  if (!user) {
    return (
      <div className="max-w-2xl mx-auto">
        <div className="text-gray-600">No user data available</div>
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto py-8">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-900">User Profile</h1>
        <p className="text-gray-600 mt-1">View and manage your account information</p>
      </div>

      {/* Action Buttons */}
      <div className="mb-6 flex space-x-3">
        {!showEditForm && !showPasswordForm && (
          <>
            <button
              onClick={() => setShowEditForm(true)}
              className="px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              Edit Profile
            </button>
            <button
              onClick={() => setShowPasswordForm(true)}
              className="px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500"
            >
              Change Password
            </button>
          </>
        )}

        {(showEditForm || showPasswordForm) && (
          <button
            onClick={() => {
              setShowEditForm(false);
              setShowPasswordForm(false);
            }}
            className="px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            Back to Profile
          </button>
        )}
      </div>

      {/* Profile Display or Forms */}
      {!showEditForm && !showPasswordForm && (
        <div className="bg-white shadow rounded-lg">
          <div className="px-4 py-5 sm:px-6">
            <h3 className="text-lg leading-6 font-medium text-gray-900">
              Account Information
            </h3>
          </div>
          <div className="border-t border-gray-200 px-4 py-5 sm:px-6">
            <dl className="grid grid-cols-1 gap-x-4 gap-y-6 sm:grid-cols-2">
              <div>
                <dt className="text-sm font-medium text-gray-500">Username</dt>
                <dd className="mt-1 text-sm text-gray-900">{user.username}</dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-gray-500">Email</dt>
                <dd className="mt-1 text-sm text-gray-900">
                  {user.email || <span className="text-gray-400">Not provided</span>}
                </dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-gray-500">Account Status</dt>
                <dd className="mt-1">
                  <span className={`px-2 py-1 text-xs font-medium rounded-full ${
                    user.status === 'active'
                      ? 'bg-green-100 text-green-800'
                      : 'bg-red-100 text-red-800'
                  }`}>
                    {user.status.charAt(0).toUpperCase() + user.status.slice(1)}
                  </span>
                </dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-gray-500">Member Since</dt>
                <dd className="mt-1 text-sm text-gray-900">
                  {new Date(user.created_at).toLocaleDateString()}
                </dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-gray-500">Last Updated</dt>
                <dd className="mt-1 text-sm text-gray-900">
                  {user.updated_at
                    ? new Date(user.updated_at).toLocaleDateString()
                    : 'Never'
                  }
                </dd>
              </div>
              <div>
                <dt className="text-sm font-medium text-gray-500">Account Active</dt>
                <dd className="mt-1 text-sm text-gray-900">
                  {user.is_active ? 'Yes' : 'No'}
                </dd>
              </div>
            </dl>
          </div>
        </div>
      )}

      {/* Edit Profile Form */}
      {showEditForm && (
        <UserForm
          user={user}
          onUpdate={handleProfileUpdate}
          onCancel={() => setShowEditForm(false)}
        />
      )}

      {/* Change Password Form */}
      {showPasswordForm && (
        <ChangePasswordForm
          onPasswordChange={handlePasswordChange}
          onCancel={() => setShowPasswordForm(false)}
        />
      )}
    </div>
  );
};

export default UserProfilePage;