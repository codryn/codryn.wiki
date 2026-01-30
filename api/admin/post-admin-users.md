# POST /admin/users

**Summary:** Create new user (admin only)

## Description

Create new user account with specified user level and temporary password

**Operation ID:** `createUser`

**Tag:** `Admin`

## Request Body


**Content-Type:** `application/json`

```json
{
  "email": "string"
  "username": "string"
  "full_name": "string"
  "temporary_password": "string"
  "user_level": "string"
  "language": "string"
}
```

*Request body is required*


## Responses


**201** - User created successfully

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "data": "ref: #/components/schemas/AdminUser"
}
```


**400** - No description


**401** - No description


**403** - No description


**500** - No description


