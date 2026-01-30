# GET /users/me/icon

**Summary:** Get current user icon

## Description

Retrieve authenticated user's profile icon (or redirect to Gravatar)

**Operation ID:** `getCurrentUserIcon`

**Tag:** `Profile`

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


**302** - Redirect to Gravatar URL


**401** - Unauthorized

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


