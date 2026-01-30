# DELETE /compendiums/{id}

**Summary:** Delete compendium

## Description

Delete compendium (owner or admin only). Fails if compendium has dependents.

**Operation ID:** `deleteCompendium`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**204** - Compendium deleted successfully


**401** - No description


**403** - No description


**404** - No description


**409** - Conflict - compendium has dependents

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


