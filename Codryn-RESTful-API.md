# Codryn API

All Codryn functionality is exposed through a RESTful API. Below are the main endpoints and their descriptions.

## Authentication
All API requests require authentication via a session token. Include the session token in the `Authorization` header of your requests:
```Authorization: Bearer YOUR_SESSION_TOKEN```

## Authentication
This endpoints include authentication, user CRUD, password reset, profile management, and admin operations.
All authentication endpoints can be used without a session token except where noted.

### Endpoints

- POST /api/v1/users - Register as a new user.
- `POST /api/v1/auth/login` - Authenticate with username and password and obtain a session token.
- POST /api/v1/auth/password-reset - Initiate password reset process.
- POST /api/v1/auth/password-reset/confirm - Initiate password reset process.

## User Profile
This endpoints manage the user profile information and settings of the current user.

### Endpoints
- GET /api/v1/users/me - Retrieve your user details.
- PUT /api/v1/users/me - Update your user details.
- DELETE /api/v1/users/me - Delete your user account.
- GET /api/v1/users/me/icon - Retrieve your user icon as image.
- PUT /api/v1/users/me/icon - Update your user icon with image.
- PUT /api/v1/users/me/password - Update your user password.
- `POST /api/v1/auth/logout` - Log out a user and invalidate the API token.

## Users
These endpoints provide access to public user information.

### Endpoints
- GET /api/v1/users/{id} - Retrieve public user details.
- GET /api/v1/users/{id}/icon - Retrieve public user icon as image.

## Admin
These endpoints are for administrative tasks and require admin privileges.

### Endpoints

## Rulesets

## Definitions

## Compendiums

## Blueprints

## Elements