# DELETE /campaigns/{id}/compendiums/{compendiumId}

**Summary:** Disassociate a compendium from a campaign

## Description

Remove the association between a compendium and campaign.
This does not delete the compendium, only removes it from the campaign.


**Operation ID:** `disassociateCampaignCompendium`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |
| `compendiumId` | path | integer | ✓ | Compendium ID to disassociate |


## Responses


**200** - Compendium disassociated successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "message": "string"
}
```


**401** - No description


**404** - Association not found

Content-Type: `application/json`

```json
{
  "success": "boolean"
  "error": "object"
}
```


**500** - No description


