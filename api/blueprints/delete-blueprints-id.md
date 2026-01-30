# DELETE /blueprints/{id}

**Summary:** Delete blueprint

## Description

Delete blueprint (owner or admin only)

**Operation ID:** `deleteBlueprint`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**204** - Blueprint deleted successfully


**401** - No description


**403** - No description


**404** - No description


**409** - Conflict - blueprint is in use

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


