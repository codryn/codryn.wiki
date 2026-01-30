# POST /rulesets/{id}/publish

**Summary:** Publish or unpublish ruleset

## Description

Make ruleset publicly visible in community directory or remove from public visibility.
Only owner can publish/unpublish.


**Operation ID:** `publishRuleset`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "publish": "boolean"
}
```

*Request body is required*


## Responses


**200** - Publish status updated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "object"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


