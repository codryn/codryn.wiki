# GET /rulesets/{id}/definitions

**Summary:** List definitions in ruleset

## Description

Get all definitions (archetypes and prototypes) for current version of ruleset.
Supports filtering by type, search, and sorting.


**Operation ID:** `listDefinitions`

**Tag:** `Definitions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `version_id` | query | integer |  | Specific version ID (defaults to current version) |
| `type` | query | string |  | Filter by definition type |
| `search` | query | string |  | Search by definition name |
| `sort` | query | string |  | Sort field |
| `offset` | query | integer |  | Number of items to skip (0-indexed) |
| `limit` | query | integer |  | Maximum number of items to return |


## Responses


**200** - Definition list retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "array"
  "filter": "ref: #/components/schemas/Filtering"
  "sort": "ref: #/components/schemas/Sorting"
  "pagination": "ref: #/components/schemas/Pagination"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


