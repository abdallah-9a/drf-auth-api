# Authentication API with Django REST Framework & Simple JWT

An **Authentication and User Management API** built with **Django REST Framework** and **Simple JWT**.
Includes user registration, login, logout with refresh token blacklisting, profile management, password change, email-based password reset, and admin-only endpoints.

## Features

- Custom user registration with duplicate email validation
- JWT login & logout (refresh token blacklisting)
- View & update authenticated user profile
- Password change for authenticated users
- Password reset via email with token validation & expiry handling
- Admin-only user management endpoints

## API Reference

| URL | Method | Description |
| --- | --- | --- |
| `api/user/register/` | `POST` | Register a new user |
| `api/user/login/` | `POST` | User login with credentials and JWT token |
| `api/user/logout/` | `POST` | Logout and blacklist refresh token |
| `api/user/profile/` | `GET` | Get logged-in user profile |
| `api/user/profile/update/` | `PUT` | Update logged-in user profile |
| `api/user/changepassword/` | `POST` | Change user password (authenticated) |
| `api/user/send-reset-password-email/` | `POST` | Send reset password email |
| `api/user/reset-password/<uidb64>/<token>/` | `POST` | Reset password using token |
| `api/admin/users/` | `GET` | List all users (admin only) |
| `api/admin/users/<id>/` | `GET` | Retrieve specific user by ID (admin only) |

## Contributing

Contributions are welcome. Fork the repository, create a feature/fix branch, and submit a pull request.
