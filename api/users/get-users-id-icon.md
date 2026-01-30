# GET /users/{id}/icon

**Summary:** Get user's icon

## Description

Get user's profile icon image or redirect to Gravatar (requires authentication)

**Operation ID:** `getUserIcon`

**Tag:** `Users`

## Parameters

| Name | In | Type | Required | Description |
|------|-----|------|----------|-------------|
| `id` | path | integer | ✓ | User ID |


## Responses


**200** - Icon image returned

Content-Type: `image/png`

```json
"string"
```

Content-Type: `image/jpeg`

```json
"string"
```

Content-Type: `image/webp`

```json
"string"
```


**302** - Redirect to Gravatar


**401** - Not authenticated

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**404** - User or icon not found

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


