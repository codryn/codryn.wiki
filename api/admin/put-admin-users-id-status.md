# PUT /admin/users/{id}/status

**Summary:** Update user status (admin only)

## Description

Enable or disable user account

**Operation ID:** `updateUserStatus`

**Tag:** `Admin`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "status": "string"
}
```

*Request body is required*


## Responses


**200** - User status updated

Content-Type: `application/json`

```json
"Reference: #/components/schemas/SuccessResponse"
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


