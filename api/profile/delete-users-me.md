# DELETE /users/me

**Summary:** Delete current user account

## Description

Soft-delete authenticated user's account (requires confirmation)

**Operation ID:** `deleteCurrentUser`

**Tag:** `Profile`

## Request Body


**Content-Type:** `application/json`

```json
{
  "confirmation": "string"
}
```

*Request body is required*


## Responses


**200** - Account deleted successfully (soft-delete)

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "object"
}
```


**400** - No description


**401** - No description


**500** - No description


