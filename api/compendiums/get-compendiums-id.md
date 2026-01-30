# GET /compendiums/{id}

**Summary:** Get compendium details

## Description

Retrieve full compendium information including dependencies

**Operation ID:** `getCompendium`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Compendium ID |


## Responses


**200** - Compendium details

Content-Type: `application/json`

```json
{
  "id": "integer"
  "name": "string"
  "caption": "string"
  "description": "string"
  "ruleset_id": "integer"
  "version": "string"
  "owner_id": "integer"
  "dependencies": "array"
  "dependents": "array"
  "blueprint_count": "integer"
  "created_at": "string"
  "updated_at": "string"
}
```


**401** - No description


**404** - No description


**500** - No description


