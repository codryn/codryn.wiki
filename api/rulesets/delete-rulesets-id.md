# DELETE /rulesets/{id}

**Summary:** Delete ruleset

## Description

Permanently delete ruleset and all versions. 
Fails if any campaigns are referencing this ruleset.


**Operation ID:** `deleteRuleset`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Ruleset deleted successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/SuccessResponse"
```


**401** - No description


**403** - Forbidden - Only owner can delete or campaigns are using ruleset

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**404** - No description


**500** - No description


