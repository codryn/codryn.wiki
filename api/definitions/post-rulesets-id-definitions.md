# POST /rulesets/{id}/definitions

**Summary:** Add definition to ruleset

## Description

Add new archetype or prototype definition to current version of ruleset.
Only owner can add definitions. Creates delta in version history.


**Operation ID:** `createDefinition`

**Tag:** `Definitions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Request Body


**Content-Type:** `application/json`

```json
"Reference: #/components/schemas/DefinitionInput"
```

*Request body is required*


## Responses


**201** - Definition created successfully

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


