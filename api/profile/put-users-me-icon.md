# PUT /users/me/icon

**Summary:** Update current user icon

## Description

Upload new profile icon for authenticated user

**Operation ID:** `updateCurrentUserIcon`

**Tag:** `Profile`

## Request Body


**Content-Type:** `multipart/form-data`

```json
{
  "icon": "string"
}
```

*Request body is required*


## Responses


**200** - Icon updated successfully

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


