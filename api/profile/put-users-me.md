# PUT /users/me

**Summary:** Update current user profile

## Description

Update authenticated user's profile (name, language, gravatar setting). Use /users/me/icon to update icon.

**Operation ID:** `updateCurrentUser`

**Tag:** `Profile`

## Request Body


**Content-Type:** `application/json`

```json
{
  "full_name": "string"
  "language": "string"
  "use_gravatar": "boolean"
}
```

*Request body is required*


## Responses


**200** - Profile updated successfully

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "ref: #/components/schemas/User"
}
```


**400** - No description


**401** - No description


**500** - No description


