# POST /compendiums/{id}/dependencies

**Summary:** Add dependency

## Description

Add a compendium dependency. Validates for circular dependencies.

**Operation ID:** `addCompendiumDependency`

**Tag:** `Compendiums`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ |  |


## Request Body


**Content-Type:** `application/json`

```json
{
  "dependency_compendium_id": "integer"
}
```

*Request body is required*


## Responses


**201** - Dependency added successfully


**400** - Bad request - circular dependency detected

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**401** - No description


**403** - No description


**404** - No description


**500** - No description


