# GET /compendiums/{slug}/versions

**Summary:** Get all versions of a compendium

## Description

List all versions of a compendium by slug name

**Operation ID:** `getCompendiumVersions`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `slug` | path | string | ✓ | Compendium slug name |


## Responses


**200** - List of versions

Content-Type: `application/json`

```json
{
  "versions": "array"
}
```


**401** - No description


**404** - No description


**500** - No description


