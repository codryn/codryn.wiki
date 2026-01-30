# GET /blueprints/count

**Summary:** Count blueprints

## Description

Get total count of blueprints with optional filtering

**Operation ID:** `countBlueprints`

**Tag:** `Blueprints`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `compendium_id` | query | integer |  |  |
| `category` | query | string |  |  |


## Responses


**200** - Blueprint count

Content-Type: `application/json`

```json
{
  "count": "integer"
}
```


**401** - No description


**500** - No description


