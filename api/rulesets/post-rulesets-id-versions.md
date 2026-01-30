# POST /rulesets/{id}/versions

**Summary:** Create new version

## Description

Create new ruleset version from a base version. System suggests semantic version increment
based on changes (major/minor/patch). GM can override suggestion.


**Operation ID:** `createVersion`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "base_version_id": "integer"
  "version_number": "string"
  "change_summary": "string"
}
```

*Request body is required*


## Responses


**201** - Version created successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/Version"
}
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


