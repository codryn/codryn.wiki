# POST /elements/{id}/assignments

**Summary:** Assign element to another element

## Description

Create an assignment relationship between elements (e.g., item to character inventory).


**Operation ID:** `assignElement`

**Tag:** `Elements`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Element ID to assign |


## Request Body


**Content-Type:** `application/json`

```json
{
  "assigned_to_element_id": "integer"
  "assignment_type": "string"
}
```

*Request body is required*


## Responses


**201** - Assignment created successfully

Content-Type: `application/json`

```json
{
  "id": "integer"
  "element_id": "integer"
  "element_name": "string"
  "assigned_to_element_id": "integer"
  "assigned_to_element_name": "string"
  "assignment_type": "string"
  "created_at": "string"
}
```


**400** - Incompatible assignment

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


