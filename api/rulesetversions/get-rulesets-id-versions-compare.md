# GET /rulesets/{id}/versions/compare

**Summary:** Compare two versions

## Description

Get detailed diff between two versions (added/removed/modified definitions)

**Operation ID:** `compareVersions`

**Tag:** `RulesetVersions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `from_version` | query | string | ✓ | Source version number |
| `to_version` | query | string | ✓ | Target version number |


## Responses


**200** - Version comparison retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/VersionComparison"
}
```


**400** - No description


**401** - No description


**403** - No description


**404** - No description


**500** - No description


