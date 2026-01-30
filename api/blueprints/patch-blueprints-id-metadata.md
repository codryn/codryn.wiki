# PATCH /blueprints/{id}/metadata

**Summary:** Update blueprint metadata

## Description

Update only the metadata fields (keywords, categories, etc.)

**Operation ID:** `updateBlueprintMetadata`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "keywords": "array"
  "category": "string"
  "subcategories": "array"
  "source": "string"
  "source_id": "string"
}
```

*Request body is required*


## Responses


**200** - Metadata updated successfully

Content-Type: `application/json`

```json
{
  "metadata": "object"
}
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


