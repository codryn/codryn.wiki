# GET /rulesets/{id}/definitions/{definitionId}

**Summary:** Get definition details

## Description

Retrieve full details of a specific definition

**Operation ID:** `getDefinition`

**Tag:** `Definitions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Definition retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/Definition"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


