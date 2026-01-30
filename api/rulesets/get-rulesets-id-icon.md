# GET /rulesets/{id}/icon

**Summary:** Get ruleset icon

## Description

Retrieve ruleset icon image

**Operation ID:** `getRulesetIcon`

**Tag:** `Rulesets`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `N/A` | N/A | N/A |  |  |


## Responses


**200** - Icon image returned

Content-Type: `image/jpeg`

```json
"string"
```

Content-Type: `image/png`

```json
"string"
```

Content-Type: `image/gif`

```json
"string"
```

Content-Type: `image/svg+xml`

```json
"string"
```

Content-Type: `image/webp`

```json
"string"
```


**401** - Unauthorized

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ErrorResponse"
```


**403** - Forbidden - No access to private ruleset

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ErrorResponse"
```


**404** - Icon not found

Content-Type: `application/json`

```json
"Reference: #/components/schemas/ErrorResponse"
```


**500** - No description


