# GET /users/{id}

**Summary:** Get user's public profile

## Description

Get public profile information for any user (requires authentication)

**Operation ID:** `getUserById`

**Tag:** `Users`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | User ID |


## Responses


**200** - User profile retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "message": "string"
  "data": "object"
}
```


**401** - Not authenticated

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**404** - User not found

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


