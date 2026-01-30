# GET /rulesets/{id}/versions/{version}

**Summary:** Get specific version

## Description

Retrieve full details of a specific version including all definitions.
Reconstructs from copy-on-write delta if needed.


**Operation ID:** `getVersion`

**Tag:** `RulesetVersions`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `version` | path | string | ✓ | Version number (e.g., "1.0.0") |


## Responses


**200** - Version retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "ref: #/components/schemas/ApiMessage"
  "data": "ref: #/components/schemas/VersionDetail"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


