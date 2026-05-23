# User Management

## Overview

The issue tracking system provides basic user management functionality to maintain user profiles and account information.

## User List

The system maintains a list of registered users with the following core attributes:

- **User ID**: Unique identifier for each user
- **Username**: Display name for authentication and identification
- **Email**: Contact email address (optional)
- **Password**: Encrypted password for authentication
- **Created Date**: Timestamp when the user account was created
- **Status**: Account status (active/inactive)

## CRUD Operations

### Create User

- New user registration through the sign-up interface
- Username and password are required fields
- Email validation ensures unique email addresses when provided
- Passwords are encrypted before storage
- Default status is "active"

### Read User

- View individual user profiles
- Browse the complete user list
- Search and filter users by username or email
- User session data retrieved during login

### Update User

- Users can modify their own profile information
- Update username (with uniqueness validation)
- Change password (with current password verification)
- Update email address (with confirmation)
- Update account status

### Delete User

- Remove user accounts from the system
- Account deletion requires authentication
- Associated issues and comments are handled according to data retention policies
- Soft delete option available to preserve data integrity
