# POST /auth/password-reset

**Summary:** Request password reset

## Description

Send password reset email with time-limited token (valid 1 hour).
Does not reveal whether email is registered (security measure).


**Operation ID:** `requestPasswordReset`

**Tag:** `Authentication`

## Request Body


**Content-Type:** `application/json`

```json
{
  "email": "string"
}
```

*Request body is required*


## Responses


**200** - Password reset email sent (or would be sent if email exists)

Content-Type: `application/json`

```json
"Reference: #/components/schemas/SuccessResponse"
```


**400** - No description


**500** - No description


