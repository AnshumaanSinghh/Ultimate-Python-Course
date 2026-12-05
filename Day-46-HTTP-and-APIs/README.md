# Day 46 - HTTP & APIs

> **Phase 5 - Professional Python** · ⏱️ ~75 min · Level: 🟡 Intermediate

[⬅️ Day 45 - Async Python](../Day-45-Async-Python/README.md) · [🏠 Course Home](../README.md) · [Day 47 - Databases with SQLite ➡️](../Day-47-Databases-with-SQLite/README.md)

---

## 🎯 What you'll learn today

- How the web works: **requests**, **responses**, **methods** and **status codes**
- How to take URLs apart and build **query strings** safely with `urllib.parse`
- How to **GET** data from a JSON API with `urllib.request`
- How to send **headers** and **POST** JSON
- How to handle `HTTPError`, `URLError` and **timeouts**
- How a server works, by running a tiny API with `http.server`

> 🔌 **No internet needed.** `lesson.py` starts its own small API on your computer and
> talks to it, exactly the way you'd talk to a real API.

---

## 📖 Lesson

### 1. HTTP in one minute

Every time your browser loads a page, it has a short conversation with a server:

```
CLIENT  ->  GET /todos/1 HTTP/1.1          <- method + path
            Host: api.example.com          <- headers (extra info)
            Accept: application/json

SERVER  ->  HTTP/1.1 200 OK                <- status code
            Content-Type: application/json <- headers
                                           <- blank line
            {"id": 1, "title": "Learn HTTP"} <- body
```

An **API** (Application Programming Interface) is a server that answers with
**data** (usually JSON) instead of web pages, so programs can talk to it.

| Method | Meaning | Example |
|--------|---------|---------|
| `GET` | read | get the list of to-dos |
| `POST` | create | add a new to-do |
| `PUT` / `PATCH` | replace / update | mark a to-do as done |
| `DELETE` | delete | remove a to-do |

| Status | Meaning |
|--------|---------|
| `2xx` | ✅ Success (`200 OK`, `201 Created`, `204 No Content`) |
| `3xx` | ↪️ Redirect (`301 Moved Permanently`) |
| `4xx` | 🙋 **Your** request is wrong (`400 Bad Request`, `401 Unauthorized`, `404 Not Found`) |
| `5xx` | 🔥 The **server** broke (`500 Internal Server Error`, `503 Service Unavailable`) |

### 2. URLs and query strings

```python
from urllib.parse import urlparse, parse_qs, urlencode

parts = urlparse("https://api.example.com/v1/search?q=python&page=2")
parts.hostname          # 'api.example.com'
parts.path              # '/v1/search'
parse_qs(parts.query)   # {'q': ['python'], 'page': ['2']}

urlencode({"q": "fish & chips", "page": 1})   # 'q=fish+%26+chips&page=1'
```

> ⚠️ Don't glue user text into URLs with f-strings: `&`, `=`, `#` and spaces break
> them. `urlencode` escapes everything for you.

### 3. GET with `urllib.request`

```python
import json
import urllib.request

with urllib.request.urlopen("https://api.example.com/todos", timeout=5) as response:
    print(response.status)                    # 200
    print(response.headers["Content-Type"])   # application/json
    todos = json.load(response)               # parse the JSON body
```

- Always use `with` so the connection is closed.
- Always pass a **`timeout`**. Without it, a stuck server can hang your program forever.
- The body arrives as **bytes**. `json.load()` / `json.loads()` turn it into Python objects.

### 4. Headers

Wrap the URL in a `Request` to add headers:

```python
request = urllib.request.Request(
    url,
    headers={"User-Agent": "my-app/1.0", "Authorization": "Bearer <token>"},
)
with urllib.request.urlopen(request, timeout=5) as response:
    data = json.load(response)
```

### 5. POST JSON

```python
payload = {"title": "Build an API client"}
request = urllib.request.Request(
    "https://api.example.com/todos",
    data=json.dumps(payload).encode("utf-8"),        # the body must be bytes
    headers={"Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(request, timeout=5) as response:
    print(response.status)       # 201 Created
    created = json.load(response)
```

### 6. Handling errors

```python
import urllib.error

try:
    with urllib.request.urlopen(url, timeout=5) as response:
        data = json.load(response)
except urllib.error.HTTPError as error:      # the server answered 4xx / 5xx
    print(error.code, error.reason)          # 404 Not Found
    print(error.read())                      # error responses have bodies too
except urllib.error.URLError as error:       # couldn't connect at all
    print("Network problem:", error.reason)
except TimeoutError:                         # connected, but the server is too slow
    print("Timed out")
```

> `HTTPError` is a subclass of `URLError`, so catch `HTTPError` **first**.

### 7. The server side

`http.server` lets you write a tiny server: subclass `BaseHTTPRequestHandler` and
write `do_GET` / `do_POST` methods. See the `TodoApiHandler` class in `lesson.py`.
For quick file sharing, `python -m http.server 8000` serves the current folder.

> 💡 Real projects usually use the third-party
> [`requests`](https://requests.readthedocs.io/) or [`httpx`](https://www.python-httpx.org/)
> libraries for clients (`requests.get(url, params=..., timeout=5).json()`), and
> frameworks like FastAPI, Flask or Django for servers. Learning `urllib` first shows
> you what those libraries do for you.

---

## ⚠️ Common mistakes

| Mistake | What happens | Fix |
|---------|--------------|-----|
| No `timeout=` | Program hangs forever on a stuck server | Always pass `timeout=` |
| Building query strings with f-strings | Broken URLs or wrong parameters when values contain `&`, spaces, `#` | `urllib.parse.urlencode(params)` |
| Passing a `str` as `data=` | `TypeError: POST data should be bytes...` | `json.dumps(obj).encode("utf-8")` |
| Forgetting `Content-Type: application/json` | Server can't parse the body (400/415) | Add the header |
| Catching `URLError` before `HTTPError` | 404s get reported as "network problems" | Catch `HTTPError` first |
| Calling `response.read()` twice | Second call returns `b""` | Store the result of the first read |
| Hard-coding API keys in code | Keys leak to GitHub | Read them from environment variables |
| Hammering an API in a loop | You get `429 Too Many Requests` or banned | Respect rate limits, back off, cache |

---

## 🧠 Pro Corner

**The layers.** `urllib.request` → `http.client` (HTTP/1.1 protocol) → `ssl`
(TLS for HTTPS) → `socket` (TCP). `urlopen` opens a **new TCP + TLS connection
every call**. Libraries like `requests.Session` and `httpx.Client` keep
connections alive in a pool, which is dramatically faster for many requests to one
host. `lesson.py` shows keep-alive with raw `http.client`.

**HTTPS verification is on by default** (since 3.4.3) using the system's trust
store via `ssl.create_default_context()`. Never "fix" certificate errors by
disabling verification. Fix the CA bundle instead.

**Idempotency and retries.** `GET`, `HEAD`, `PUT` and `DELETE` are *idempotent*:
repeating them has the same effect as doing them once, so they're safe to retry.
`POST` isn't. Retrying a timed-out payment `POST` might charge twice, which is why
payment APIs accept an `Idempotency-Key` header. Retry `429`/`503` with exponential
backoff and honour the `Retry-After` header.

**Streaming large downloads.** `response.read()` loads everything into memory.
For big files, read in chunks: `shutil.copyfileobj(response, file)` or
`iter(lambda: response.read(64 * 1024), b"")`.

**Concurrency for many requests.** Requests are I/O-bound: use a
`ThreadPoolExecutor` with `urllib`/`requests` (Day 44) or `httpx.AsyncClient` /
`aiohttp` with `asyncio` (Day 45). Always bound concurrency with a semaphore or pool size.

**Testing code that calls APIs.** Don't hit the real API in unit tests. Use
`unittest.mock.patch("urllib.request.urlopen")` (Day 41), or spin up a local
`http.server` like this lesson does for integration tests.

**HTTP/2 and HTTP/3.** The standard library speaks only HTTP/1.1. `httpx` supports
HTTP/2, which sends many requests over one connection.

---

## 🏋️ Practice

Open [`exercises.py`](exercises.py), fill in each function, and run:

```bash
python exercises.py
```

The self-check starts a small local API automatically, so your functions have a real
server to talk to.

| # | Exercise | Level |
|---|----------|-------|
| 1 | Build a URL with query parameters | 🟢 |
| 2 | Take a URL apart | 🟢 |
| 3 | Get the status code (even for errors) | 🟢 |
| 4 | GET JSON | 🟢 |
| 5 | POST JSON | 🟡 |
| 6 | Timeouts | 🟡 |
| 7 | An API client class with auth and custom errors | 🔴 |

Stuck? Peek at [`solutions.py`](solutions.py).

---

## 💼 Interview questions

<details>
<summary><b>Q1. What's the difference between a 401 and a 403?</b></summary>

`401 Unauthorized` means "I don't know who you are": authentication is missing or
invalid (send credentials). `403 Forbidden` means "I know who you are, and you're not
allowed": the user is authenticated but lacks permission.
</details>

<details>
<summary><b>Q2. What does idempotent mean, and which HTTP methods are idempotent?</b></summary>

An operation is idempotent if doing it many times has the same effect as doing it once.
`GET`, `HEAD`, `PUT`, `DELETE` and `OPTIONS` are idempotent. `POST` (and usually `PATCH`)
are not. It matters for safe automatic retries.
</details>

<details>
<summary><b>Q3. Why should every network call have a timeout?</b></summary>

Without one, a call to a server that accepts the connection but never answers can block
forever, tying up a thread, a worker, or the entire program. Timeouts turn hangs into
errors that you can handle, log and retry.
</details>

<details>
<summary><b>Q4. How would you call 1,000 API endpoints quickly in Python?</b></summary>

The work is I/O-bound, so run requests concurrently: a `ThreadPoolExecutor` with a
pooled session (`requests.Session`), or `asyncio` with `httpx.AsyncClient`/`aiohttp`.
Limit concurrency (semaphore or pool size), reuse connections, respect rate limits
(`429` + `Retry-After`), and retry idempotent requests with backoff.
</details>

---

## ✅ Checklist

- [ ] I ran `lesson.py` and read every comment (both the server and the client side)
- [ ] I can explain methods, status codes, headers and bodies
- [ ] I can build query strings with `urlencode`
- [ ] I can GET and POST JSON with `urllib.request`
- [ ] I always set a timeout and handle `HTTPError` / `URLError`
- [ ] I passed all 🟢 exercises
- [ ] (Pro) I built the `ApiClient` class in the 🔴 challenge

---

## 📚 Further reading

- [`urllib.request`](https://docs.python.org/3/library/urllib.request.html)
- [`urllib.parse`](https://docs.python.org/3/library/urllib.parse.html)
- [`http.server`](https://docs.python.org/3/library/http.server.html)
- [`http.HTTPStatus`](https://docs.python.org/3/library/http.html#http.HTTPStatus)
- [MDN - An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview)
- [MDN - HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status)

---

[⬅️ Day 45](../Day-45-Async-Python/README.md) · [🏠 Course Home](../README.md) · [Day 47 ➡️](../Day-47-Databases-with-SQLite/README.md)
