# POST /blueprints/search

**Summary:** Search blueprints

## Description

Search and filter blueprints with pagination

**Operation ID:** `searchBlueprints`

**Tag:** `Blueprints`

## Request Body


**Content-Type:** `application/json`

```json
{
  "compendium_ids": "array"
  "name": "string"
  "description": "string"
  "keyword": "string"
  "category": "string"
  "subcategory": "string"
  "property_filters": "object"
  "limit": "integer"
  "offset": "integer"
}
```

*Request body is required*


## Responses


**200** - Search results

Content-Type: `application/json`

```json
{
  "results": "array"
  "filtering": "ref: #/components/schemas/ApiFilterResponse"
  "sorting": "ref: #/components/schemas/ApiSortingResponse"
  "pagination": "ref: #/components/schemas/ApiPaginationResponse"
}
```


**400** - No description


**401** - No description


**500** - No description


