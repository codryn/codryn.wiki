# POST /compendiums

**Summary:** Create a new compendium

## Description

Create a new compendium with metadata and optional dependencies.
Compendiums are versioned collections of blueprints.


**Operation ID:** `createCompendium`

**Tag:** `Compendiums`

## Request Body


**Content-Type:** `application/json`

```json
{
  "name": "string"
  "caption": "string"
  "description": "string"
  "ruleset_id": "integer"
  "version": "string"
  "dependencies": "array"
}
```

*Request body is required*


## Responses


**201** - Compendium created successfully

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
  "created_at": "string"
  "updated_at": "string"
}
```


**400** - No description


**401** - No description


**409** - Conflict - compendium name already exists

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


