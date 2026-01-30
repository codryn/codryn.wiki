# GET /compendiums/{id}/dependents

**Summary:** Get compendiums depending on this one

## Description

List all compendiums that have this compendium as a dependency

**Operation ID:** `getCompendiumDependents`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**200** - List of dependent compendiums

Content-Type: `application/json`

```json
{
  "dependents": "array"
}
```


**401** - No description


**404** - No description


**500** - No description


