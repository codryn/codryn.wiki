# POST /auth/login

**Summary:** User login

## Description

Authenticate user with email/username and password. Creates session and returns session token.
Single active session per user - new login invalidates previous session.


**Operation ID:** `login`

**Tag:** `Authentication`

## Request Body


**Content-Type:** `application/json`

```json
{
  "identifier": "string"
  "password": "string"
}
```

*Request body is required*


## Responses


**200** - Login successful

Content-Type: `application/json`

```json
"Reference: #/components/schemas/LoginResponse"
```


**400** - No description


**401** - Invalid credentials or account disabled/deleted

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**429** - Rate limit exceeded (5 failed attempts per 15 minutes)

Content-Type: `application/json`

```json
"Reference: #/components/schemas/Error"
```


**500** - No description


