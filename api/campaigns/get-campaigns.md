# GET /campaigns

**Summary:** List user campaigns

## Description

Get all campaigns owned by or shared with current user.
Supports search, filtering, sorting, and pagination.


**Operation ID:** `listCampaigns`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Campaign list retrieved successfully

Content-Type: `application/json`

```json
{
  "success": "ref: #/components/schemas/ApiSuccess"
  "data": "array"
}
```


**401** - No description


**500** - No description


