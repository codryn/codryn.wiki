# POST /auth/password-reset/confirm

**Summary:** Complete password reset

## Description

Reset password using valid token from email

**Operation ID:** `confirmPasswordReset`

**Tag:** `Authentication`

## Request Body


**Content-Type:** `application/json`

```json
{
  "token": "string"
  "password": "string"
  "password_confirmation": "string"
}
```

*Request body is required*


## Responses


**200** - Password reset successful

Content-Type: `application/json`

```json
"Reference: #/components/schemas/SuccessResponse"
```


**400** - Invalid or expired token, or password validation failed

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


