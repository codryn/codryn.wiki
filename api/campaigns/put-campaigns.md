# PUT /campaigns

**Summary:** Create new campaign

## Description

Create a new campaign based on a selected ruleset and version.
Initial setup includes naming the campaign.


**Operation ID:** `createCampaign`

**Tag:** `Campaigns`

## Request Body


**Content-Type:** `application/json`

```json
{
  "name": "string"
  "ruleset_id": "integer"
  "ruleset_version_id": "integer"
}
```

*Request body is required*


## Responses


**201** - Campaign created successfully

Content-Type: `application/json`

```json
{
  "$ref": "#/components/schemas/ApiSuccess"
  "data": "ref: #/components/schemas/Campaign"
}
```


**400** - No description


**401** - No description


**500** - No description


