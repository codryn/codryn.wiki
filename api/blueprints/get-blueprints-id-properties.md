# GET /blueprints/{id}/properties

**Summary:** Get blueprint properties with metadata

## Description

Retrieve all properties with mutability and type information

**Operation ID:** `getBlueprintProperties`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**200** - Properties with metadata

Content-Type: `application/json`

```json
{
  "properties": "object"
}
```


**401** - No description


**404** - No description


**500** - No description


