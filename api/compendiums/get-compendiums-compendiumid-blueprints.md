# GET /compendiums/{compendiumId}/blueprints

**Summary:** List blueprints in compendium

## Description

Get all blueprints belonging to a specific compendium

**Operation ID:** `listBlueprintsByCompendium`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `compendiumId` | path | integer | ✓ |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - List of blueprints

Content-Type: `application/json`

```json
{
  "blueprints": "array"
  "filtering": "ref: #/components/schemas/ApiFilterResponse"
  "sorting": "ref: #/components/schemas/ApiSortingResponse"
  "pagination": "ref: #/components/schemas/ApiPaginationResponse"
}
```


**401** - No description


**404** - No description


**500** - No description


