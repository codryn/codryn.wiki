# GET /blueprints/{id}

**Summary:** Get blueprint by ID

## Description

Retrieve full blueprint details including properties and metadata

**Operation ID:** `getBlueprintById`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**200** - Blueprint details

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Blueprint"
```


**401** - No description


**404** - No description


**500** - No description


