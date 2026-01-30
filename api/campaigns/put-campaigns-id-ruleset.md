# PUT /campaigns/{id}/ruleset

**Summary:** Upgrade campaign to new ruleset version

## Description

Upgrade campaign to a different version of the same ruleset.
Shows impact analysis and requires explicit confirmation.


**Operation ID:** `upgradeCampaignRuleset`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "new_version_id": "integer"
  "confirmed": "boolean"
}
```

*Request body is required*


## Responses


**200** - Campaign upgraded successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "object"
}
```


**400** - Bad request - confirmation required or invalid version

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**401** - No description


**403** - Forbidden - Only campaign owner can upgrade

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**404** - No description


**500** - No description


