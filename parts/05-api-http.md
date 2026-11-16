# Part 5 – API Testing & HTTP (Week 8)

## 5.1 How the web works (say this in interviews)

When you type a URL and press Enter:

1. **DNS** turns the domain (`saucedemo.com`) into an IP address.
2. The browser opens a **TCP connection**; for `https`, a **TLS handshake** sets up encryption.
3. The browser sends an **HTTP request** (method, URL, headers, maybe a body).
4. The server returns an **HTTP response** (status code, headers, body).
5. The browser parses HTML, downloads CSS/JS/images (more requests), runs JavaScript, and renders the page.

## 5.2 HTTP request and response

```text
POST /api/login HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer eyJhbGciOi...

{"email":"asha@example.com","password":"secret"}
```

```text
HTTP/1.1 200 OK
Content-Type: application/json
Set-Cookie: session=abc123; HttpOnly; Secure; SameSite=Lax

{"token":"eyJ...","user":{"id":7,"name":"Asha"}}
```

## 5.3 HTTP methods

| Method | Purpose | Body? | Idempotent? | Example |
|---|---|---|---|---|
| GET | Read | No | Yes | `GET /users/7` |
| POST | Create / action | Yes | No | `POST /users` |
| PUT | Replace whole resource | Yes | Yes | `PUT /users/7` |
| PATCH | Change part | Yes | Usually | `PATCH /users/7 {"name":"A"}` |
| DELETE | Remove | Rarely | Yes | `DELETE /users/7` |
| OPTIONS | What is allowed (CORS preflight) | No | Yes | |
| HEAD | Like GET, headers only | No | Yes | |

**Idempotent** = calling it twice has the same effect as calling it once.

## 5.4 Status codes (memorise these)

| Code | Name | Meaning / when you see it |
|---|---|---|
| 200 | OK | Success with body |
| 201 | Created | New resource created (POST) |
| 204 | No Content | Success, no body (often DELETE) |
| 301 / 302 | Moved / Found | Redirect |
| 304 | Not Modified | Cached copy is still valid |
| 400 | Bad Request | Malformed input |
| 401 | Unauthorized | Not logged in / bad token |
| 403 | Forbidden | Logged in, but not allowed |
| 404 | Not Found | Resource does not exist |
| 405 | Method Not Allowed | Wrong method for the URL |
| 409 | Conflict | Duplicate / state conflict |
| 422 | Unprocessable Entity | Valid format, invalid data (validation) |
| 429 | Too Many Requests | Rate limited |
| 500 | Internal Server Error | Server crashed / unhandled error |
| 502 / 503 / 504 | Bad Gateway / Unavailable / Timeout | Server or proxy problems |

**Interview favourite:** 401 vs 403 – 401 means "who are you?" (not authenticated); 403 means "I know you, but you can't do this" (not authorised).

## 5.5 Headers you should know

| Header | Purpose |
|---|---|
| `Content-Type` | Format of the body (`application/json`, `multipart/form-data`) |
| `Accept` | Format the client wants back |
| `Authorization` | Credentials, e.g. `Bearer <token>` or `Basic base64(user:pass)` |
| `Cookie` / `Set-Cookie` | Session cookies |
| `Cache-Control` | Caching rules |
| `Access-Control-Allow-Origin` | CORS: which sites may read the response |
| `Content-Security-Policy` | Which scripts/styles the page may load |
| `Strict-Transport-Security` | Force HTTPS |
| `X-Frame-Options` | Block clickjacking (framing) |
| `X-Content-Type-Options: nosniff` | Stop MIME sniffing |

## 5.6 Authentication types

| Type | How it works | Test points |
|---|---|---|
| Session cookie | Server stores session; browser sends cookie | HttpOnly/Secure flags, logout invalidates session, expiry |
| JWT (Bearer token) | Signed token holding user claims; sent in `Authorization` header | Expiry, tampered token rejected, no sensitive data inside (it is only base64, not encrypted) |
| API key | Static key in header or query | Not in URLs or logs, can be revoked |
| OAuth 2.0 | Third-party login (Google etc.) issues tokens | Redirect URI validation, scopes |
| Basic auth | `user:pass` base64 in header | Only over HTTPS |

## 5.7 REST vs GraphQL vs SOAP

| | REST | GraphQL | SOAP |
|---|---|---|---|
| Endpoints | Many (`/users`, `/orders`) | One (`/graphql`) | One per service |
| Format | JSON usually | JSON | XML |
| Data fetched | Fixed per endpoint | Client asks for exact fields | Fixed (WSDL contract) |
| Errors | HTTP status codes | Often 200 with `errors` array | SOAP fault |

## 5.8 CORS in plain words

A page on site A cannot read responses from site B unless B says it's allowed, using `Access-Control-Allow-Origin`. It protects users from malicious sites reading their data from other sites. **Bug to look for:** an API that echoes any `Origin` back **and** sets `Access-Control-Allow-Credentials: true` – any website could read logged-in users' data.

## 5.9 What to test in an API (checklist)

- [ ] Correct status code for success and each failure
- [ ] Response body: required fields present, correct types, correct values
- [ ] Schema / contract matches the documentation (Swagger/OpenAPI)
- [ ] Data really changed (read back after create/update/delete)
- [ ] Authentication: no token → 401; invalid/expired token → 401
- [ ] Authorisation: user A cannot read/change user B's data (IDOR) → 403/404
- [ ] Input validation: missing fields, wrong types, empty strings, very long strings, special characters, negative numbers, boundary values
- [ ] Duplicate requests (create twice) handled
- [ ] Pagination, sorting, filtering parameters
- [ ] Error messages are helpful but don't leak internals (stack traces, SQL)
- [ ] Performance: response time within limits
- [ ] Security headers, rate limiting on login, no sensitive data in responses (passwords, full card numbers, DOB unless needed)

## 5.10 Postman essentials

| Feature | Use |
|---|---|
| Collections | Group requests |
| Environments | `{{baseUrl}}`, `{{token}}` per environment (dev/staging) |
| Pre-request scripts | Generate data or get a token before a request |
| Tests tab | `pm.test("status 200", () => pm.response.to.have.status(200));` |
| Variables | `pm.environment.set("token", pm.response.json().token);` |
| Collection Runner / Newman | Run a collection in CI: `newman run collection.json -e env.json` |

```javascript
// Postman Tests tab
pm.test("status is 200", () => pm.response.to.have.status(200));
pm.test("has an id", () => pm.expect(pm.response.json().id).to.be.a("number"));
pm.test("fast enough", () => pm.expect(pm.response.responseTime).to.be.below(800));
pm.environment.set("userId", pm.response.json().id);
```

## 5.11 JSON and schema validation

```typescript
// simple manual shape check in a Playwright API test
const body = await res.json();
expect(body).toEqual(expect.objectContaining({
  id: expect.any(Number),
  email: expect.stringContaining('@'),
  roles: expect.arrayContaining(['viewer']),
}));
```

For full schema validation, use `ajv` (JSON Schema validator) or `zod` with the schema from the API docs.

## 5.12 Common API bugs you have found (use as interview stories)

- Unauthenticated endpoint returning personal data (balances, dates of birth)
- CORS allowing any origin with credentials
- No rate limit on login → brute force possible
- User enumeration: "user not found" vs "wrong password" messages differ
- Token passed in the URL (ends up in logs and history)
- Server error (500) on unexpected input instead of a 400 with a message
