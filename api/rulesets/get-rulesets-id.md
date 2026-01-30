# GET /rulesets/{id}

**Summary:** Get ruleset details

## Description

Get full details of a specific ruleset including current version information

**Operation ID:** `getRuleset`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Ruleset retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "ref: #/components/schemas/Ruleset"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


