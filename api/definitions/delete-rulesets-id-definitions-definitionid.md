# DELETE /rulesets/{id}/definitions/{definitionId}

**Summary:** Remove definition from ruleset

## Description

Remove definition from current version. Creates delta in version history.
Only owner can delete. This is a breaking change (suggests major version increment).


**Operation ID:** `deleteDefinition`

**Tag:** `Definitions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Definition deleted successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "object"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


