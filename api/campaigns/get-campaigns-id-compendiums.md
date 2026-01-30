# GET /campaigns/{id}/compendiums

**Summary:** List compendiums associated with a campaign

## Description

Get all compendiums currently associated with a campaign, ordered by name.


**Operation ID:** `listCampaignCompendiums`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Campaign ID |


## Responses


**200** - List of associated compendiums

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "array"
}
```


**401** - No description


**500** - No description


