# PUT /campaigns/{id}/ruleset-version

**Summary:** Update campaign to new ruleset version

## Description

Migrate campaign to a new ruleset version with compendium version mappings.
All associated compendiums must have versions available for the target ruleset.
This operation is transactional - either all compendiums are updated or none.


**Operation ID:** `updateCampaignRulesetVersion`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "ruleset_version_id": "integer"
  "compendium_version_mappings": "array"
}
```

*Request body is required*


## Responses


**200** - Ruleset version updated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "object"
}
```


**400** - Validation error or missing compendium versions

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "error": "object"
}
```


**401** - No description


**500** - No description


