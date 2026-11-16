# Part 5B – API Testing: Manual & Automation in Depth (Weeks 7–8)

Practice APIs (free, public, safe): **restful-booker.herokuapp.com** (auth + bookings CRUD), **reqres.in** (users), **jsonplaceholder.typicode.com** (posts, read-mostly), **petstore.swagger.io** (Swagger UI), **countries.trevorblades.com** (GraphQL).

## 5B.1 The API testing process (manual first, then automate)

1. **Understand the API:** read the Swagger/OpenAPI docs or ask for them; list endpoints, methods, auth, request/response fields, error codes.
2. **Explore manually** in Postman or curl: send real requests, see real responses, note surprises.
3. **Design test cases** per endpoint: positive, negative, boundary, auth, security, data integrity (5B.6).
4. **Execute manually** once and log bugs with full request/response evidence.
5. **Automate** the stable, valuable cases (Postman collection → Newman, or Playwright/RestAssured code).
6. **Run in CI** on every deployment; report results.

## 5B.2 Reading Swagger / OpenAPI documentation

Open `https://petstore.swagger.io` and look at one endpoint, e.g. `POST /pet`:

| Section | What it tells you | What you test from it |
|---|---|---|
| Path + method | `POST /pet` | Correct method; wrong method → 405 |
| Parameters | path/query/header params, required or optional, types | Missing required → 400; wrong type; boundaries |
| Request body schema | Fields, types, required list, enums, formats, min/max | Each required field missing; invalid enum; too long |
| Responses | 200/201 body schema, 400/404/405 errors | Status codes and response shape |
| Security | API key / OAuth / Bearer | No/invalid token → 401/403 |
| Examples | Sample payloads | Starting point for your tests |

"Try it out" sends a real request from the browser – a quick way to explore. Postman can **import** an OpenAPI file and create a collection automatically (Import → paste the `swagger.json` URL).

## 5B.3 Postman step by step

**1. Workspace and collection:** create a collection "Restful Booker"; add folders: Auth, Bookings, Negative.

**2. Environment and variables:**

| Variable | Initial value | Current value |
|---|---|---|
| `baseUrl` | https://restful-booker.herokuapp.com | same |
| `username` | admin | admin |
| `password` | (leave empty in shared files) | password123 |
| `token` | | set by a script |
| `bookingId` | | set by a script |

Use them as `{{baseUrl}}/booking/{{bookingId}}`. **Variable scopes** (narrowest wins): local → data (CSV) → environment → collection → global. Keep secrets in **current value** only (not synced/shared), or in a vault.

**3. Auth request with a test script that saves the token (Tests / Post-response tab):**

```javascript
// POST {{baseUrl}}/auth   body (raw JSON): {"username":"{{username}}","password":"{{password}}"}
pm.test("status 200", () => pm.response.to.have.status(200));
const body = pm.response.json();
pm.test("token returned", () => pm.expect(body.token).to.be.a("string").and.not.empty);
pm.environment.set("token", body.token);          // chaining: next requests use {{token}}
```

**4. Create booking and save its id:**

```javascript
// POST {{baseUrl}}/booking
pm.test("status 200", () => pm.response.to.have.status(200));
const json = pm.response.json();
pm.test("booking has id", () => pm.expect(json.bookingid).to.be.a("number"));
pm.test("name saved", () => pm.expect(json.booking.firstname).to.eql(pm.variables.get("firstName")));
pm.environment.set("bookingId", json.bookingid);
```

**5. Pre-request script – generate unique data before sending:**

```javascript
pm.variables.set("firstName", "QA" + Date.now());
pm.variables.set("checkin", new Date().toISOString().slice(0, 10));
// body uses {"firstname":"{{firstName}}", ...}
```

**6. Update with auth (Headers: `Cookie: token={{token}}`) and delete; then GET → expect 404.**

## 5B.4 Postman test script cookbook

```javascript
pm.test("status is 201", () => pm.response.to.have.status(201));
pm.test("status is 2xx", () => pm.expect(pm.response.code).to.be.within(200, 299));
pm.test("JSON content type", () => pm.response.to.have.header("Content-Type", /application\/json/));
pm.test("fast enough", () => pm.expect(pm.response.responseTime).to.be.below(800));

const data = pm.response.json();
pm.test("fields and types", () => {
  pm.expect(data).to.have.property("id");
  pm.expect(data.id).to.be.a("number");
  pm.expect(data.email).to.match(/@/);
  pm.expect(data.roles).to.include("viewer");
});
pm.test("array not empty and sorted by id", () => {
  pm.expect(data.items).to.be.an("array").that.is.not.empty;
  const ids = data.items.map(i => i.id);
  pm.expect(ids).to.eql([...ids].sort((a, b) => a - b));
});
pm.test("no sensitive fields", () => {
  pm.expect(data).to.not.have.any.keys("password", "passwordHash", "ssn");
});
pm.test("error message for missing field", () => {
  pm.expect(pm.response.code).to.eql(400);
  pm.expect(data.error).to.include("email");
});

// JSON schema validation inside Postman
const schema = { type: "object", required: ["id", "email"],
  properties: { id: { type: "number" }, email: { type: "string" } } };
pm.test("matches schema", () => pm.response.to.have.jsonSchema(schema));
```

## 5B.5 Data-driven runs, runner, mocks, docs

- **Collection Runner:** run a whole collection in order, set iterations, choose environment; see pass/fail per request.
- **Data file (CSV/JSON):** each row is one iteration; columns become variables.

```text
firstname,lastname,price,expectedStatus
Asha,Rao,150,200
,Rao,150,500
Asha,Rao,-1,200
```

```javascript
// use the data variable in a test
pm.test("expected status", () => pm.response.to.have.status(Number(pm.iterationData.get("expectedStatus"))));
```

- **Newman** runs the same in CI: `newman run collection.json -e qa.json -d data.csv -r cli,junit` (Part 6D.3).
- **Mock server:** Postman can serve saved example responses at a mock URL – the front end or your tests can use it before the real API exists.
- **Documentation:** Postman generates API docs from the collection; keep descriptions on each request.
- **Flows/sequence control:** `pm.execution.setNextRequest("Delete booking")` changes the next request in the runner.

## 5B.6 Writing API test cases (template + worked example)

| ID | Endpoint | Scenario | Request / data | Expected | Type |
|---|---|---|---|---|---|
| API_BK_001 | POST /booking | Create with all valid fields | valid body | 200, body echoes values, `bookingid` is a number | Positive |
| API_BK_002 | POST /booking | Missing `firstname` | body without firstname | 400 with message (a 500 here is a bug) | Negative |
| API_BK_003 | POST /booking | `totalprice` as string "abc" | wrong type | 400 validation error | Negative |
| API_BK_004 | POST /booking | `totalprice` = 0, -1, very large | boundaries | Business rule respected; no 500 | Boundary |
| API_BK_005 | POST /booking | checkout before checkin | invalid dates | 400 / rejected | Negative |
| API_BK_006 | POST /booking | 10,000-character firstname | very long input | 400 or truncated safely; no 500 | Boundary |
| API_BK_007 | POST /booking | `<script>` in firstname | XSS payload | Stored as text, escaped when shown in UI | Security |
| API_BK_008 | GET /booking/{id} | Existing id | valid id | 200, schema matches | Positive |
| API_BK_009 | GET /booking/{id} | Non-existent / text / negative id | 999999, "abc", -1 | 404 (not 500) | Negative |
| API_BK_010 | PUT /booking/{id} | No token | no Cookie | 403, data unchanged | Auth |
| API_BK_011 | PUT /booking/{id} | Expired / forged token | bad token | 403/401 | Auth |
| API_BK_012 | PUT /booking/{id} | Other user's booking | user A token, user B id | 403/404 (IDOR check) | Security |
| API_BK_013 | DELETE /booking/{id} | Valid token | | 201/204, then GET → 404 | Positive |
| API_BK_014 | DELETE /booking/{id} | Delete twice | same id | Second call 404/405, no 500 | Negative |
| API_BK_015 | GET /booking?firstname=x | Filter by name | query param | Only matching ids returned | Positive |
| API_BK_016 | Any | Wrong method (PATCH on /booking) | | 404/405 | Negative |
| API_BK_017 | Any | Wrong Content-Type (text/plain) | | 415 or 400 | Negative |
| API_BK_018 | Any | Response time | normal load | < 800 ms | Performance |

**Checklist per endpoint:** status codes · response body values · schema/types · headers · data really persisted (read back) · error messages useful but not leaking internals · auth (none/invalid/expired/other user) · input validation (missing, null, empty, wrong type, too long, special characters, Unicode, boundaries) · idempotency/duplicates · pagination/sorting/filtering · response time.

## 5B.7 curl for quick checks and bug reports

```bash
curl -i https://restful-booker.herokuapp.com/booking/1                 # -i shows status + headers
curl -s -X POST https://restful-booker.herokuapp.com/auth \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password123"}'
curl -s -X PATCH https://restful-booker.herokuapp.com/booking/1 \
  -H "Content-Type: application/json" -H "Cookie: token=<token>" \
  -d '{"totalprice":999}'
curl -s -o /dev/null -w "%{http_code} %{time_total}s\n" https://reqres.in/api/users/2   # status + time only
curl -v https://example.com                                             # full request/response debug
```

Chrome DevTools → Network → right-click a request → **Copy as cURL** – paste it into the bug report so developers can reproduce exactly.

## 5B.8 Playwright API framework – structure

```text
api-tests/
  clients/BookingClient.ts      one class per resource: methods for each endpoint
  data/bookingFactory.ts        builders for valid/invalid payloads
  schemas/booking.schema.ts     response schemas (zod)
  fixtures/api.ts               provides clients + auth token to tests
  tests/booking.crud.spec.ts
  tests/booking.negative.spec.ts
  tests/booking.auth.spec.ts
  playwright.config.ts          project "api" with baseURL
```

**Client class (keeps URLs and headers out of tests):**

```typescript
import type { APIRequestContext } from '@playwright/test';
import type { Booking } from '../data/bookingFactory';

export class BookingClient {
  constructor(private request: APIRequestContext, private token?: string) {}

  private auth() { return this.token ? { Cookie: `token=${this.token}` } : {}; }

  create(b: Booking)              { return this.request.post('/booking', { data: b }); }
  get(id: number)                 { return this.request.get(`/booking/${id}`); }
  search(params: Record<string, string>) { return this.request.get('/booking', { params }); }
  update(id: number, b: Booking)  { return this.request.put(`/booking/${id}`, { data: b, headers: this.auth() }); }
  patch(id: number, p: Partial<Booking>) { return this.request.patch(`/booking/${id}`, { data: p, headers: this.auth() }); }
  delete(id: number)              { return this.request.delete(`/booking/${id}`, { headers: this.auth() }); }
}
```

**Data factory (unique valid data + easy invalid variants):**

```typescript
export interface Booking {
  firstname: string; lastname: string; totalprice: number; depositpaid: boolean;
  bookingdates: { checkin: string; checkout: string }; additionalneeds?: string;
}

export const validBooking = (overrides: Partial<Booking> = {}): Booking => ({
  firstname: `QA${Date.now()}`, lastname: 'Auto', totalprice: 150, depositpaid: true,
  bookingdates: { checkin: '2026-12-01', checkout: '2026-12-05' }, additionalneeds: 'Breakfast',
  ...overrides,
});

export const without = <T extends object>(obj: T, key: keyof T) => {
  const copy = { ...obj }; delete copy[key]; return copy;
};
```

**Fixture providing an authenticated client:**

```typescript
import { test as base } from '@playwright/test';
import { BookingClient } from '../clients/BookingClient';

export const test = base.extend<{ bookings: BookingClient; adminBookings: BookingClient }>({
  bookings: async ({ request }, use) => use(new BookingClient(request)),
  adminBookings: async ({ request }, use) => {
    const res = await request.post('/auth', { data: { username: 'admin', password: process.env.API_PASS ?? 'password123' } });
    const { token } = await res.json();
    await use(new BookingClient(request, token));
  },
});
export { expect } from '@playwright/test';
```

## 5B.9 Schema validation with zod (and ajv)

```typescript
// schemas/booking.schema.ts      npm i -D zod
import { z } from 'zod';

export const BookingSchema = z.object({
  firstname: z.string().min(1),
  lastname: z.string(),
  totalprice: z.number().int().nonnegative(),
  depositpaid: z.boolean(),
  bookingdates: z.object({
    checkin: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
    checkout: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
  }),
  additionalneeds: z.string().optional(),
}).strict();                      // .strict(): fails if the API adds unexpected fields (e.g. leaked data)

export const CreateResponseSchema = z.object({ bookingid: z.number(), booking: BookingSchema });
```

```typescript
// tests/booking.crud.spec.ts
import { test, expect } from '../fixtures/api';
import { validBooking, without } from '../data/bookingFactory';
import { BookingSchema, CreateResponseSchema } from '../schemas/booking.schema';

test('create returns a valid booking', async ({ bookings }) => {
  const res = await bookings.create(validBooking());
  expect(res.status()).toBe(200);
  const parsed = CreateResponseSchema.safeParse(await res.json());
  expect(parsed.success, JSON.stringify(parsed.error?.issues)).toBe(true);
});

test('missing firstname is rejected with 4xx, not 500', async ({ request }) => {
  const res = await request.post('/booking', { data: without(validBooking(), 'firstname') });
  expect(res.status(), 'server errors on bad input are bugs').toBeLessThan(500);
  expect(res.status()).toBeGreaterThanOrEqual(400);
});

test('update persists', async ({ adminBookings }) => {
  const { bookingid } = await (await adminBookings.create(validBooking())).json();
  await adminBookings.patch(bookingid, { totalprice: 777 });
  const read = await (await adminBookings.get(bookingid)).json();
  expect(BookingSchema.parse(read).totalprice).toBe(777);
});
```

**ajv alternative** (when you have an OpenAPI/JSON Schema file): `const validate = new Ajv().compile(schemaJson); expect(validate(body), JSON.stringify(validate.errors)).toBe(true);`

## 5B.10 Data-driven negative tests in Playwright

```typescript
const invalidPayloads = [
  { name: 'price as text', body: validBooking({ totalprice: 'abc' as unknown as number }) },
  { name: 'empty firstname', body: validBooking({ firstname: '' }) },
  { name: 'checkout before checkin', body: validBooking({ bookingdates: { checkin: '2026-12-05', checkout: '2026-12-01' } }) },
  { name: 'very long name', body: validBooking({ firstname: 'a'.repeat(10_000) }) },
];

for (const c of invalidPayloads) {
  test(`rejects ${c.name}`, async ({ request }) => {
    const res = await request.post('/booking', { data: c.body });
    expect.soft(res.status(), `${c.name}: got ${res.status()}`).toBeGreaterThanOrEqual(400);
    expect(res.status(), 'never a server crash').toBeLessThan(500);
  });
}
```

Note: real public demo APIs often accept bad data – when a test like this fails, that is a **finding** to report, not a test to delete.

## 5B.11 RestAssured (Java) in depth

**Maven dependencies:** `io.rest-assured:rest-assured`, `io.rest-assured:json-schema-validator`, `com.fasterxml.jackson.core:jackson-databind`, `org.testng:testng`.

**Base specification (set it up once and reuse it everywhere):**

```java
public class BaseApiTest {
    protected static RequestSpecification spec;
    protected static ResponseSpecification okJson;

    @BeforeClass
    public static void setUp() {
        spec = new RequestSpecBuilder()
            .setBaseUri(System.getProperty("baseUri", "https://restful-booker.herokuapp.com"))
            .setContentType(ContentType.JSON)
            .addFilter(new RequestLoggingFilter())      // log requests
            .addFilter(new ResponseLoggingFilter())     // log responses
            .build();
        okJson = new ResponseSpecBuilder()
            .expectStatusCode(200)
            .expectContentType(ContentType.JSON)
            .expectResponseTime(lessThan(2000L))
            .build();
    }

    protected String token() {
        return given().spec(spec)
            .body(Map.of("username", "admin", "password", "password123"))
        .when().post("/auth")
        .then().statusCode(200)
            .extract().path("token");                    // extract a value for chaining
    }
}
```

**POJO (a Java class mapped to JSON by Jackson):**

```java
@JsonInclude(JsonInclude.Include.NON_NULL)
public class Booking {
    public String firstname, lastname, additionalneeds;
    public int totalprice;
    public boolean depositpaid;
    public BookingDates bookingdates;
    public static class BookingDates { public String checkin, checkout; }

    public static Booking valid() {
        Booking b = new Booking();
        b.firstname = "QA" + System.currentTimeMillis(); b.lastname = "Auto";
        b.totalprice = 150; b.depositpaid = true; b.additionalneeds = "Breakfast";
        b.bookingdates = new BookingDates();
        b.bookingdates.checkin = "2026-12-01"; b.bookingdates.checkout = "2026-12-05";
        return b;
    }
}
```

**CRUD test with chaining, deserialization and schema validation:**

```java
public class BookingApiTest extends BaseApiTest {

    @Test
    public void bookingLifecycle() {
        Booking input = Booking.valid();

        int id = given().spec(spec).body(input)                       // POJO -> JSON (serialization)
            .when().post("/booking")
            .then().spec(okJson)
                .body("booking.firstname", equalTo(input.firstname))   // Hamcrest matcher on a JSON path
                .body("bookingid", notNullValue())
                .extract().path("bookingid");

        Booking read = given().spec(spec)
            .when().get("/booking/{id}", id)                           // path parameter
            .then().spec(okJson)
                .body(matchesJsonSchemaInClasspath("schemas/booking.json"))
                .extract().as(Booking.class);                          // JSON -> POJO (deserialization)
        Assert.assertEquals(read.totalprice, 150);

        given().spec(spec).cookie("token", token()).body(Map.of("totalprice", 999))
            .when().patch("/booking/{id}", id)
            .then().statusCode(200).body("totalprice", equalTo(999));

        given().spec(spec).cookie("token", token())
            .when().delete("/booking/{id}", id)
            .then().statusCode(201);

        given().spec(spec).when().get("/booking/{id}", id).then().statusCode(404);
    }
}
```

**Negative and data-driven tests (TestNG DataProvider):**

```java
public class BookingNegativeTest extends BaseApiTest {

    @Test
    public void updateWithoutTokenIsForbidden() {
        int id = given().spec(spec).body(Booking.valid()).post("/booking")
            .then().extract().path("bookingid");
        given().spec(spec).body(Booking.valid())
            .when().put("/booking/{id}", id)
            .then().statusCode(403);
    }

    @DataProvider(name = "badIds")
    public Object[][] badIds() { return new Object[][] {{"999999999"}, {"abc"}, {"-1"}}; }

    @Test(dataProvider = "badIds")
    public void unknownIdsReturn404(String id) {
        given().spec(spec).when().get("/booking/" + id)
            .then().statusCode(anyOf(is(404), is(400)));
    }
}
```

**Other RestAssured features:**

| Feature | Example |
|---|---|
| Query params | `.queryParam("firstname", "Asha")` |
| Headers | `.header("Authorization", "Bearer " + token)` |
| Basic / OAuth2 auth | `.auth().preemptive().basic(u, p)` / `.auth().oauth2(token)` |
| Form data / multipart | `.formParam("a", "1")` / `.multiPart(new File("a.png"))` |
| JSON path on lists | `.body("data.id", hasItems(1, 2))`, `.body("data.size()", greaterThan(0))` |
| Extract full response | `Response r = ...extract().response(); r.jsonPath().getList("data.email")` |
| Log only on failure | `.log().ifValidationFails()` |
| Response time | `.time(lessThan(1500L))` |

**JSON schema file** `src/test/resources/schemas/booking.json` (short version):

```json
{
  "type": "object",
  "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],
  "properties": {
    "firstname": { "type": "string" },
    "totalprice": { "type": "integer", "minimum": 0 },
    "depositpaid": { "type": "boolean" },
    "bookingdates": {
      "type": "object",
      "required": ["checkin", "checkout"],
      "properties": {
        "checkin": { "type": "string", "format": "date" },
        "checkout": { "type": "string", "format": "date" }
      }
    }
  }
}
```

## 5B.12 Other API automation tools (know they exist)

| Tool | One line |
|---|---|
| Karate | BDD-style API tests in `.feature` files, with no Java code needed; built-in assertions and mocks |
| pytest + requests | Python API tests: `requests.post(url, json=body)` + `assert r.status_code == 201` |
| SuperTest / Axios + Jest | JavaScript API tests for Node services |
| Newman | Runs Postman collections in CI (Part 6D.3) |
| Schemathesis | Generates many test inputs automatically from an OpenAPI spec (property-based testing) |

## 5B.13 Testing GraphQL APIs

GraphQL has **one endpoint** (`POST /graphql`). The body contains a **query** (read) or a **mutation** (write), plus optional **variables**. Errors often come back with **status 200** and an `errors` array, so always check `errors`.

```typescript
test('GraphQL query returns country by code', async ({ request }) => {
  const res = await request.post('https://countries.trevorblades.com/graphql', {
    data: {
      query: `query Country($code: ID!) { country(code: $code) { name capital currency } }`,
      variables: { code: 'IN' },
    },
  });
  expect(res.status()).toBe(200);
  const body = await res.json();
  expect(body.errors).toBeUndefined();
  expect(body.data.country).toMatchObject({ name: 'India', capital: 'New Delhi' });
});

test('GraphQL invalid field returns errors', async ({ request }) => {
  const res = await request.post('https://countries.trevorblades.com/graphql', {
    data: { query: '{ country(code: "IN") { notAField } }' },
  });
  const body = await res.json();
  expect(body.errors?.length).toBeGreaterThan(0);
});
```

**In Postman:** choose Body → GraphQL; write the query in one box and the variables in the other.

**What to test in GraphQL:**
- missing required variables and wrong types;
- requesting fields you aren't authorised to see;
- very deep or nested queries, which can be used for denial of service;
- batching many queries in one request;
- introspection should be disabled in production;
- pagination (`first`, `after`);
- mutations validate their input and check permissions.

## 5B.14 Contract testing (Pact): the concept

- **The problem:** the front end (consumer) and the API (provider) are built separately, so a renamed field breaks the app only after it is deployed.
- **What a contract test does:** the consumer's tests record what they expect (request and response shape) in a **pact file**. The provider's CI replays those expectations against the real API and fails if the API breaks them.
- **Tools:** Pact is the most common; Spring Cloud Contract is another. A **Pact Broker** shares contracts between teams and answers "can I deploy?".
- **How it differs from schema tests:** schema tests check the API against its own spec. Contract tests check it against what consumers actually use.
- **Interview line:** "Contract tests catch breaking API changes early without running full end-to-end tests."

## 5B.15 API security checks (hands-on)

| Check | How to test | It's a bug if |
|---|---|---|
| No auth | Remove the token or cookie | Data is returned (expect 401) |
| Invalid or expired token | Change one character; use an old token | It is accepted |
| IDOR (broken object-level authorisation) | Log in as user A and request user B's id | B's data is returned or changed |
| Role escalation | A normal user calls an admin endpoint, or adds `"role":"admin"` to a profile update | It is allowed |
| Mass assignment | Send extra fields such as `"isVerified":true` or `"balance":9999` | The server saves them |
| Rate limiting | 50 quick login attempts | No 429 and no lockout |
| User enumeration | Compare the message, status and timing for an unknown user against a wrong password | They differ |
| Injection | `' OR 1=1--`, `{"$ne":null}` (NoSQL), `<script>` in fields | 500 errors, data leak, or the script is stored and executed |
| Sensitive data exposure | Read every response field | Passwords or hashes, full card numbers, tokens, or DOB returned unnecessarily |
| Transport | Call the API over `http://` | It works without redirecting to HTTPS |
| CORS | Send `Origin: https://evil.example` | The origin is echoed back with `Access-Control-Allow-Credentials: true` |
| Error handling | Malformed JSON, wrong types | Stack traces, SQL errors or server versions in the response |
| Large payloads | A 10 MB body, an array of 10,000 items | The server crashes or slows down |
| Tokens in URLs | Look at query strings | Tokens or passwords in URLs (they end up in logs) |

```bash
# CORS check with curl: look at the Access-Control-Allow-* response headers
curl -i -H "Origin: https://evil.example" https://api.example.com/profile

# No-auth check: the same request without a token should return 401
curl -i https://api.example.com/users/2
```

The **OWASP API Security Top 10** covers these themes, so mention it in interviews. Only test systems you are authorised to test.

## 5B.16 API performance checks

- Record the **response time** in every functional test, with `expect(duration).toBeLessThan(800)` in Playwright or `pm.response.responseTime` in Postman.
- Check that **pagination** keeps responses small and that **large lists** don't time out.
- Load-test critical endpoints with **k6 or JMeter** (Part 8.13): p95 latency, error rate, and throughput under the expected number of users.
- Compare response times before and after a release. A drop in speed is a bug too.

```typescript
test('search responds within 800 ms', async ({ request }) => {
  const start = Date.now();
  const res = await request.get('/booking?firstname=Asha');
  expect(res.ok()).toBeTruthy();
  expect(Date.now() - start).toBeLessThan(800);
});
```

## 5B.17 API testing interview questions

| Question | Answer |
|---|---|
| What is an API? | A contract that lets one program talk to another. For web APIs that means HTTP requests and responses, usually JSON. |
| What do you test in an API? | Status codes, response body and schema, headers, whether data is saved, error handling, authentication and authorisation, input validation, performance, security. |
| How do you start testing an API with no UI? | Read the Swagger/OpenAPI spec, explore with Postman or curl, design test cases per endpoint, then automate the stable ones. |
| Manual vs automated API testing? | Manual testing (Postman) is for exploring and investigating; automated tests (Playwright, RestAssured, Newman) are for regression in CI. |
| How do you chain requests in Postman? | Save values from a response with `pm.environment.set` in the test script, then use `{{variable}}` in the next request. |
| Pre-request script vs test script? | The pre-request script runs before sending (generate data, get a token); the test script runs after (assertions, save values). |
| How do you do data-driven testing in Postman? | Collection Runner or Newman with a CSV or JSON data file; read values with `{{column}}` or `pm.iterationData`. |
| Environment vs global vs collection variables? | Environment variables differ per environment (QA, staging); collection variables are shared within a collection; global variables apply to the whole workspace. |
| How do you validate a response schema? | `jsonSchema` in Postman, zod or ajv in Playwright, `matchesJsonSchemaInClasspath` in RestAssured. |
| What are serialization and deserialization? | Object to JSON (for the request) and JSON to object (from the response), for example Jackson POJOs in RestAssured. |
| What is a RequestSpecification in RestAssured? | A reusable bundle of base URI, headers, content type and filters shared across tests. |
| How do you handle authentication in API tests? | Get a token in a setup step or fixture and reuse it; test missing, invalid and expired tokens separately; read secrets from environment variables. |
| 401 vs 403? | 401 means not authenticated; 403 means authenticated but not permitted. |
| PUT vs PATCH vs POST? | PUT replaces, PATCH partially updates, POST creates; PUT and PATCH act on existing resource ids. |
| What is idempotency, and why test it? | Sending the same request twice has the same effect as once. It protects against duplicate payments or orders when clients retry. |
| What is IDOR? | Accessing another user's object by changing an id. Test it with two users. |
| How do you test pagination? | First, last and empty pages, page-size limits, totals, no duplicates or gaps across pages, invalid page values. |
| How do you test file upload APIs? | Multipart requests; type and size limits; malicious file names; download the file back and compare. |
| How do you test GraphQL? | Send queries and mutations via POST, check `errors` even on a 200, check authorisation on fields, deep-query limits and introspection. |
| What is contract testing? | Consumer expectations are recorded and verified against the provider (Pact) to catch breaking changes early. |
| What are mocking and stubbing, and when do you use them? | Fake responses for dependencies (third-party or unfinished APIs), using WireMock, Postman mocks or `page.route`. |
| How do you test API performance? | Response-time assertions in functional tests; load tests with k6 or JMeter for p95 latency and error rate. |
| How do you report an API bug? | Endpoint, method, the full request (as curl), the response (status, body, headers), expected vs actual, environment, request ID. |
| What makes an API test flaky? | Shared data, depending on test order, assumptions about time or date, external services. Fix with unique data, each test's own setup, and mocks. |
| Which API bugs have you found? | An unauthenticated endpoint leaking balances and dates of birth, CORS allowing any origin with credentials, no login rate limit, user enumeration, 500 errors on bad input. |

## 5B.18 Part 5B checklist

- [ ] Read a Swagger spec and list every endpoint with its auth and required fields
- [ ] Build a Postman collection with environments, an auth script, chaining and 10+ test scripts
- [ ] Run the collection data-driven with a CSV in the Runner and with Newman
- [ ] Write 18+ API test cases for one resource (positive, negative, auth, boundary)
- [ ] Reproduce 5 requests with curl, including Copy as cURL from DevTools
- [ ] Build the Playwright API framework: client class, data factory, fixtures, zod schemas
- [ ] Write the RestAssured CRUD + negative tests with POJOs and a JSON schema
- [ ] Test one GraphQL API (a query, a mutation and an error case)
- [ ] Run the security checklist (5B.15) against a demo API you are allowed to test
- [ ] Answer all 25 interview questions in 5B.17 out loud without notes
