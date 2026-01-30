# GET /rulesets

**Summary:** List rulesets

## Description

List rulesets accessible to current user (owned + published community rulesets).
Supports filtering, sorting, and pagination as per API documentation.

**Filtering**: Use format `filter=field[operator]value`, e.g., `filter=name[like]dragon`
Supported operators: eq, ne, lt, lte, gt, gte, like, in

**Sorting**: Use format `sort=field` or `sort=-field` for descending, e.g., `sort=-created_at,name`
Prefix with `-` for descending order, `+` or no prefix for ascending.

**Pagination**: Use `offset` (default 0) and `limit` (default 20, max 100)


**Operation ID:** `listRulesets`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Ruleset list retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "array"
  "sort": "ref: #/components/schemas/ApiSortResponse"
  "filter": "ref: #/components/schemas/ApiFilterResponse"
  "pagination": "ref: #/components/schemas/ApiPaginationResponse"
}
```


**400** - No description


**401** - No description


**500** - No description


