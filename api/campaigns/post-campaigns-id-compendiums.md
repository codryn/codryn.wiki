# POST /campaigns/{id}/compendiums

**Summary:** Associate a compendium with a campaign

## Description

Associate a compendium with a campaign to make its blueprints available for instantiation.
Validates that compendium's ruleset version matches campaign's ruleset version.


**Operation ID:** `associateCampaignCompendium`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "compendium_id": "integer"
}
```

*Request body is required*


## Responses


**201** - Compendium associated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "string"
}
```


**400** - Bad request - validation error or version mismatch

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "error": "object"
}
```


**401** - No description


**404** - Campaign or compendium not found

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "error": "object"
}
```


**500** - No description


