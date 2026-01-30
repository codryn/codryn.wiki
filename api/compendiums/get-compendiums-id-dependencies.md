# GET /compendiums/{id}/dependencies

**Summary:** Get compendium dependencies

## Description

List all compendiums this one depends on

**Operation ID:** `getCompendiumDependencies`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Responses


**200** - List of dependencies

Content-Type: `application/json`

```json
{
  "dependencies": "array"
}
```


**401** - No description


**404** - No description


**500** - No description


