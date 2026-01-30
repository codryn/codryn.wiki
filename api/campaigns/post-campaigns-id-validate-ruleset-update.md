# POST /campaigns/{id}/validate-ruleset-update

**Summary:** Validate ruleset version update before applying

## Description

Check if campaign can be migrated to target ruleset version.
Returns available compendium versions and validation errors if any.
Use this endpoint before calling updateCampaignRulesetVersion.


**Operation ID:** `validateCampaignRulesetUpdate`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "target_ruleset_version_id": "integer"
}
```

*Request body is required*


## Responses


**200** - Validation result

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "object"
}
```


**401** - No description


**500** - No description


