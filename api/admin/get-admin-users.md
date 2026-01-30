# GET /admin/users

**Summary:** List all users (admin only)

## Description

Retrieve list of all users with filtering, sorting, and pagination.

**Filtering**: Use format `filter=field[operator]value`, e.g., `filter=user_level[eq]admin`
Supported operators: eq, ne, lt, lte, gt, gte, like, in

**Sorting**: Use format `sort=field` or `sort=-field` for descending, e.g., `sort=-created_at,email`
Prefix with `-` for descending order, `+` or no prefix for ascending.

**Pagination**: Use `offset` (default 0) and `limit` (default 20, max 100)


**Operation ID:** `listUsers`

**Tag:** `Admin`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Users list retrieved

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


**403** - No description


**500** - No description


