# PUT /users/me/password

**Summary:** Change current user password

## Description

Update authenticated user's password (requires current password)

**Operation ID:** `changePassword`

**Tag:** `Profile`

## Request Body


**Content-Type:** `application/json`

```json
{
  "current_password": "string"
  "new_password": "string"
  "new_password_confirmation": "string"
}
```

*Request body is required*


## Responses


**200** - Password changed successfully

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "object"
}
```


**400** - Validation error (passwords don't match, weak password)

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ValidationError"
```


**401** - Current password incorrect or session invalid

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


