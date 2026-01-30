# PUT /elements/{id}

**Summary:** Update element

## Description

Update element name, description, and mutable properties.
Immutable properties cannot be modified (must update blueprint instead).


**Operation ID:** `updateElement`

**Tag:** `Elements`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Element ID |


## Request Body


**Content-Type:** `application/json`

```json
{
  "name": "string"
  "description": "string"
  "mutable_properties": "object"
}
```

*Request body is required*


## Responses


**200** - Element updated successfully

Content-Type: `application/json`

```json
{
  "id": "integer"
  "name": "string"
  "description": "string"
  "mutable_properties": "object"
  "updated_at": "string"
}
```


**400** - Invalid properties or attempted to modify immutable properties

Content-Type: `application/json`

```json
{
  "error": "string"
  "message": "string"
  "attempted_properties": "array"
}
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


