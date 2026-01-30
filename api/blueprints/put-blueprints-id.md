# PUT /blueprints/{id}

**Summary:** Update blueprint

## Description

Update blueprint properties and metadata

**Operation ID:** `updateBlueprint`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "name": "string"
  "description": "string"
  "properties": "object"
  "metadata": "object"
}
```

*Request body is required*


## Responses


**200** - Blueprint updated successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Blueprint"
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


