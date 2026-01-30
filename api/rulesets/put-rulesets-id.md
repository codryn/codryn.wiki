# PUT /rulesets/{id}

**Summary:** Update ruleset metadata

## Description

Update ruleset name and description. Does not create a new version.
Only owner can update. Published rulesets can still be updated.
Use /rulesets/{id}/icon to update icon.


**Operation ID:** `updateRuleset`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "name": "string"
  "description": "string"
}
```

*Request body is required*


## Responses


**200** - Ruleset updated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "ref: #/components/schemas/Ruleset"
}
```


**400** - No description


**401** - No description


**403** - Forbidden - Only owner can update ruleset

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**404** - No description


**500** - No description


