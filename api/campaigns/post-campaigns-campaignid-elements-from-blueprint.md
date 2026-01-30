# POST /campaigns/{campaignId}/elements/from-blueprint

**Summary:** Instantiate element from blueprint

## Description

Create a campaign element by instantiating a blueprint.
Mutable properties are deep-copied, immutable properties remain linked to blueprint.


**Operation ID:** `instantiateElementFromBlueprint`

**Tag:** `Campaigns`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `campaignId` | path | integer | ✓ | Campaign ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "blueprint_id": "integer"
  "name": "string"
  "description": "string"
  "mutable_property_overrides": "object"
}
```

*Request body is required*


## Responses


**201** - Element created successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ElementDetail"
```


**400** - Invalid blueprint or properties

Content-Type: `application/json`

```json
{
  "error": "string"
  "message": "string"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


