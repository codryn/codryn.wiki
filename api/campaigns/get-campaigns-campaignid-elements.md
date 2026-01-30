# GET /campaigns/{campaignId}/elements

**Summary:** List campaign elements

## Description

List all elements in a campaign with optional filtering.
Elements are instances of blueprints created within campaigns.


**Operation ID:** `listCampaignElements`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `campaignId` | path | integer | ✓ | Campaign ID |
| `element_type` | query | string |  | Filter by element type |
| `blueprint_id` | query | integer |  | Filter by blueprint |
| `search` | query | string |  | Search by name |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - List of elements

Content-Type: `application/json`

```json
{
  "results": "array"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


