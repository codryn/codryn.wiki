# PUT /rulesets/{id}/icon

**Summary:** Update ruleset icon

## Description

Upload new icon for ruleset. Only owner can update.

**Operation ID:** `updateRulesetIcon`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Request Body


**Content-Type:** `multipart/form-data`

```json
{
  "icon": "string"
}
```

*Request body is required*


## Responses


**200** - Icon updated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "string"
  "data": "ref: #/components/schemas/Ruleset"
}
```


**400** - No description


**401** - No description


**403** - Forbidden - Only owner can update icon

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ErrorResponse"
```


**404** - No description


**500** - No description


