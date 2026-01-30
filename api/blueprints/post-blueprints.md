# POST /blueprints

**Summary:** Create a new blueprint

## Description

Create a blueprint template in a compendium. Validates properties against definition schema.


**Operation ID:** `createBlueprint`

**Tag:** `Blueprints`

## Request Body


**Content-Type:** `application/json`

```json
{
  "compendium_id": "integer"
  "name": "string"
  "description": "string"
  "definition_id": "integer"
  "properties": "object"
  "metadata": "object"
  "overlay_target_blueprint_id": "integer"
}
```

*Request body is required*


## Responses


**201** - Blueprint created successfully

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Blueprint"
```


**400** - No description


**401** - No description


**403** - No description


**500** - No description


