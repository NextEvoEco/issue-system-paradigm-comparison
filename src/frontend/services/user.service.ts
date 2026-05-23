/**
 * User Management Service
 *
 * Service for user management API calls including profile operations,
 * password changes, user listing, and administrative functions.
 *
 * Trace IDs:
 * - FN-FE-SERVICE-001 to FN-FE-SERVICE-005
 * - SDS-INT-PRES-001, SDS-DES-APP-005
 * - CAS-INT-PRES-002, CAS-INT-API-001
 * - DC-USER-001, DC-USER-002, DC-USER-005
 * - CSS: FL-FE-009
 */

import api from './api';

/**
 * User profile data interface
 */
export interface UserProfile {
  id: number;
  username: string;
  email: string | null;
  status: string;
  created_at: string;
  updated_at: string | null;
  is_active: boolean;
  is_deleted: boolean;
}

/**
 * User profile update data interface
 */
export interface UserProfileUpdate {
  username?: string;
  email?: string;
}

/**
 * Password change data interface
 */
export interface PasswordChangeData {
  current_password: string;
  new_password: string;
  confirm_password: string;
}

/**
 * User status update data interface
 */
export interface UserStatusUpdate {
  status: 'active' | 'inactive';
}

/**
 * User list response interface
 */
export interface UserListResponse {
  users: UserProfile[];
  total: number;
  page: number;
  page_size: number;
}

/**
 * User Service Class
 *
 * Provides methods for user management operations.
 *
 * Trace: FN-FE-SERVICE-001 to FN-FE-SERVICE-005, DC-USER-001
 */
class UserService {
  /**
   * Get user profile by ID
   *
   * Trace: FN-FE-SERVICE-001, FR-USER-001, FR-USER-004
   */
  async getUserProfile(userId: number): Promise<UserProfile> {
    const response = await api.get<UserProfile>(`/api/users/${userId}`);
    return response.data;
  }

  /**
   * Update user profile
   *
   * Trace: FN-FE-SERVICE-002, FR-USER-004, DC-USER-002
   */
  async updateUserProfile(userId: number, profileData: UserProfileUpdate): Promise<UserProfile> {
    const response = await api.put<UserProfile>(`/api/users/${userId}`, profileData);
    return response.data;
  }

  /**
   * Change user password
   *
   * Trace: FN-FE-SERVICE-003, FR-USER-005, DC-USER-003
   */
  async changePassword(userId: number, passwordData: PasswordChangeData): Promise<void> {
    await api.post(`/api/users/${userId}/change-password`, passwordData);
  }

  /**
   * List all users with search and pagination
   *
   * Trace: FN-FE-SERVICE-004, FR-USER-002, FR-USER-003, DC-USER-005
   */
  async listUsers(search?: string, skip = 0, limit = 20): Promise<UserListResponse> {
    const params = new URLSearchParams();
    if (search) params.append('search', search);
    params.append('skip', skip.toString());
    params.append('limit', limit.toString());

    const response = await api.get<UserListResponse>('/api/users/', { params });
    return response.data;
  }

  /**
   * Update user account status (admin only)
   *
   * Trace: FR-USER-006, DC-USER-004, DC-USER-005
   */
  async updateUserStatus(userId: number, statusData: UserStatusUpdate): Promise<UserProfile> {
    const response = await api.put<UserProfile>(`/api/users/${userId}/status`, statusData);
    return response.data;
  }

  /**
   * Delete user account
   *
   * Trace: FN-FE-SERVICE-005, FR-USER-007, DC-USER-005
   */
  async deleteUserAccount(userId: number, hardDelete = false): Promise<void> {
    await api.delete(`/api/users/${userId}`, {
      params: { hard_delete: hardDelete }
    });
  }
}

// Export singleton instance
export default new UserService();