# GET /compendiums

**Summary:** List all accessible compendiums

## Description

List compendiums with optional filtering

**Operation ID:** `listCompendiums`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `ruleset_id` | query | integer |  | Filter by ruleset |
| `name` | query | string |  | Filter by name pattern |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - List of compendiums

Content-Type: `application/json`

```json
{
  "compendiums": "array"
  "filtering": "ref: #/components/schemas/ApiFilterResponse"
  "sorting": "ref: #/components/schemas/ApiSortingResponse"
  "pagination": "ref: #/components/schemas/ApiPaginationResponse"
}
```


**401** - No description


**500** - No description


