# PUT /compendiums/{id}

**Summary:** Update compendium

## Description

Update compendium metadata (owner or admin only)

**Operation ID:** `updateCompendium`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "caption": "string"
  "description": "string"
}
```

*Request body is required*


## Responses


**200** - Compendium updated successfully

Content-Type: `application/json`

```json
{
  "id": "integer"
  "name": "string"
  "caption": "string"
  "description": "string"
  "updated_at": "string"
}
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


