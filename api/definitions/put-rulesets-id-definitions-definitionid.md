# PUT /rulesets/{id}/definitions/{definitionId}

**Summary:** Update definition metadata

## Description

Update definition name and description only.
Cannot modify properties or structure - must create new version for that.
Only owner can update.


**Operation ID:** `updateDefinition`

**Tag:** `Definitions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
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


**200** - Definition updated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/Definition"
}
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


