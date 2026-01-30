# GET /users/me

**Summary:** Get current user profile

## Description

Retrieve authenticated user's profile information

**Operation ID:** `getCurrentUser`

**Tag:** `Profile`

## Responses


**200** - User profile retrieved

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "ref: #/components/schemas/User"
}
```


**401** - No description


**500** - No description


