# POST /blueprints/{id}/duplicate

**Summary:** Duplicate blueprint

## Description

Create a copy of an existing blueprint

**Operation ID:** `duplicateBlueprint`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "new_name": "string"
  "new_compendium_id": "integer"
}
```

*Request body is required*


## Responses


**201** - Blueprint duplicated successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Blueprint"
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


