# GET /elements/{id}

**Summary:** Get element details

## Description

Retrieve full element details including mutable properties (from element)
and immutable properties (from blueprint).


**Operation ID:** `getElement`

**Tag:** `Elements`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | Element ID |


## Responses


**200** - Element details

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ElementDetail"
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


