# GET /rulesets/{id}/versions

**Summary:** List ruleset versions

## Description

Get version history for a ruleset with change summaries (paginated)

**Operation ID:** `listVersions`

**Tag:** `RulesetVersions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `offset` | query | integer |  | Number of items to skip (0-indexed) |
| `limit` | query | integer |  | Maximum number of items to return |


## Responses


**200** - Version list retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "array"
  "filter": "ref: #/components/schemas/ApiFilterResponse"
  "sort": "ref: #/components/schemas/ApiSortingResponse"
  "pagination": "ref: #/components/schemas/ApiPaginationResponse"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


