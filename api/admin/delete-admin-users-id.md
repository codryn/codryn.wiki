# DELETE /admin/users/{id}

**Summary:** Permanently purge user (admin only)

## Description

Permanently delete soft-deleted user and all associated data

**Operation ID:** `purgeUser`

**Tag:** `Admin`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**200** - User purged successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/SuccessResponse"
```


**400** - User not soft-deleted (must be deleted first)

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


