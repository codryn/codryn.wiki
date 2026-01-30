# POST /auth/register

**Summary:** Register new user

## Description

Create new user account with email, username, password, and preferences.
Icon can be uploaded after registration using PUT /users/me/icon.


**Operation ID:** `registerUser`

**Tag:** `Authentication`

## Request Body


**Content-Type:** `application/json`

```json
{
  "email": "string"
  "username": "string"
  "full_name": "string"
  "password": "string"
  "password_confirmation": "string"
  "language": "string"
  "use_gravatar": "boolean"
}
```

*Request body is required*


## Responses


**201** - User registered successfully

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "ref: #/components/schemas/User"
}
```


**400** - Validation error (duplicate email/username, invalid format, etc.)

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ValidationError"
```


**409** - Conflict - Email or username already exists

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ValidationError"
```


**500** - No description


