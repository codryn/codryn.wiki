# POST /rulesets

**Summary:** Create new ruleset

## Description

Create a new ruleset with name and description.
Initial version 1.0.0 is automatically created.
A default icon is assigned; use PUT /rulesets/{id}/icon to upload a custom icon.


**Operation ID:** `createRuleset`

**Tag:** `Rulesets`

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


**201** - Ruleset created successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/Ruleset"
}
```


**400** - No description


**401** - No description


**500** - No description


