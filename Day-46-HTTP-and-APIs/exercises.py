"""
Day 46 - Exercises
==================

How to work through this file
-----------------------------
1. Read each exercise and replace `pass  # TODO` with your code.
2. Run the file:   python exercises.py
3. The self-check at the bottom STARTS A SMALL LOCAL API for your functions
   to talk to (no internet needed) and tells you which exercises pass.
4. Stuck for more than 10 minutes? Peek at solutions.py, then try again
   without looking.

Levels:  🟢 Beginner   🟡 Intermediate   🔴 Pro challenge

The local test API has these endpoints:
    GET  /status/<code>   -> answers with that status code, e.g. /status/404
    GET  /json            -> {"name": "Ada", "languages": ["Python", "C"]}
    POST /echo            -> 201 + {"received": <your JSON>, "content_type": ...}
    GET  /slow?seconds=N  -> waits N seconds, then answers "finally!" (plain text)
    GET  /secure          -> needs header  Authorization: Bearer secret123
    GET  /broken          -> 500 + {"error": "server exploded"}
Error responses have a JSON body like {"error": "..."}.
"""

import json
import urllib.error
import urllib.parse
import urllib.request


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Build a URL with query parameters
# -----------------------------------------------------------------------------
def build_url(base, path, params=None):
    """Join base and path with exactly one "/" between them, and add a query
    string built with urllib.parse.urlencode if params is given.

    >>> build_url("https://api.example.com", "/search", {"q": "python tips", "page": 2})
    'https://api.example.com/search?q=python+tips&page=2'
    >>> build_url("https://api.example.com/", "users")
    'https://api.example.com/users'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Take a URL apart
# -----------------------------------------------------------------------------
def parse_url(url):
    """Return a dict with the scheme, host, path and query params of `url`.
    Each param should map to a single string (the first value).

    >>> parse_url("https://shop.com/items?color=red&size=M")
    {'scheme': 'https', 'host': 'shop.com', 'path': '/items', 'params': {'color': 'red', 'size': 'M'}}
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Get the status code (even for errors)
# -----------------------------------------------------------------------------
def get_status(url):
    """Send a GET request and return the HTTP status code as an int.
    Error statuses (404, 500, ...) must be RETURNED, not raised.
    Use a timeout of 5 seconds.

    >>> get_status(BASE + "/status/404")
    404
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - GET JSON
# -----------------------------------------------------------------------------
def get_json(url):
    """GET `url` (timeout 5 s) and return the decoded JSON body.

    >>> get_json(BASE + "/json")["name"]
    'Ada'
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - POST JSON
# -----------------------------------------------------------------------------
def post_json(url, payload):
    """POST `payload` (a dict) as JSON to `url` with the header
    Content-Type: application/json. Return a tuple (status_code, decoded_json).

    >>> post_json(BASE + "/echo", {"x": 1})
    (201, {'received': {'x': 1}, 'content_type': 'application/json'})
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Timeouts
# -----------------------------------------------------------------------------
def fetch_text(url, timeout):
    """GET `url` with the given timeout and return the body as a str.
    If the server is too slow, return None instead of crashing.
    Tip: a timeout can show up as TimeoutError OR as a urllib.error.URLError.

    >>> fetch_text(BASE + "/slow?seconds=0", timeout=2)
    'finally!'
    >>> fetch_text(BASE + "/slow?seconds=1", timeout=0.1) is None
    True
    """
    pass  # TODO: write your code here


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - An API client class with auth and custom errors
# -----------------------------------------------------------------------------
class ApiError(Exception):
    """Raised when the API answers with an error status.

    Store the status code in self.status and the message in self.message,
    and call super().__init__ so str(error) shows something useful,
    e.g. "401: unauthorized".
    """

    def __init__(self, status, message):
        pass  # TODO: write your code here


class ApiClient:
    """A small reusable client for one API.

    >>> client = ApiClient(BASE, token="secret123")
    >>> client.get("/secure", page=2)
    {'user': 'ana', 'params': {'page': '2'}}
    """

    def __init__(self, base_url, token):
        pass  # TODO: store what you need

    def get(self, path, **params):
        """GET base_url + path with params as the query string, sending the
        header  Authorization: Bearer <token>. Return the decoded JSON.
        On an HTTP error, raise ApiError(status, message) where message is the
        "error" value from the JSON error body."""
        pass  # TODO: write your code here


# =============================================================================
# SELF-CHECK - run this file to test your answers:   python exercises.py
# You don't need to understand this part yet. It's a tiny test runner
# plus a small local API for your functions to call.
# =============================================================================
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BASE = ""   # filled in when the test server starts, e.g. "http://127.0.0.1:54321"


class _TestApi(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type="application/json"):
        data = body.encode("utf-8") if isinstance(body, str) else json.dumps(body).encode("utf-8")
        try:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        except OSError:
            pass  # the client gave up (e.g. a timeout test)

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)
        query = {k: v[0] for k, v in urllib.parse.parse_qs(url.query).items()}
        if url.path.startswith("/status/"):
            code = int(url.path.rsplit("/", 1)[-1])
            self._send(code, {"status": code})
        elif url.path == "/json":
            self._send(200, {"name": "Ada", "languages": ["Python", "C"]})
        elif url.path == "/slow":
            time.sleep(float(query.get("seconds", "1")))
            self._send(200, "finally!", "text/plain")
        elif url.path == "/secure":
            if self.headers.get("Authorization") != "Bearer secret123":
                self._send(401, {"error": "unauthorized"})
            else:
                self._send(200, {"user": "ana", "params": query})
        elif url.path == "/broken":
            self._send(500, {"error": "server exploded"})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        if self.path != "/echo":
            self._send(404, {"error": "not found"})
            return
        try:
            received = json.loads(raw)
        except json.JSONDecodeError:
            self._send(400, {"error": "body must be JSON"})
            return
        self._send(201, {"received": received, "content_type": self.headers.get("Content-Type")})

    def log_message(self, format, *args):
        pass  # keep the output quiet


def _check(label, test):
    """Run one test function and print PASS/FAIL without crashing."""
    try:
        test()
    except AssertionError as error:
        print(f"  [FAIL] {label} -> {error}")
        return False
    except Exception as error:  # a bug in the exercise code
        print(f"  [FAIL] {label} -> {type(error).__name__}: {error}")
        return False
    print(f"  [PASS] {label}")
    return True


def _test_ex1():
    got = build_url("https://api.example.com", "/search", {"q": "python tips", "page": 2})
    assert got == "https://api.example.com/search?q=python+tips&page=2", f"got {got!r}"
    got = build_url("https://api.example.com/", "users")
    assert got == "https://api.example.com/users", f"no params and one slash expected, got {got!r}"
    got = build_url("https://x.io", "find", {"q": "a&b"})
    assert got == "https://x.io/find?q=a%26b", f"special characters must be escaped, got {got!r}"


def _test_ex2():
    got = parse_url("https://shop.com/items?color=red&size=M")
    expected = {"scheme": "https", "host": "shop.com", "path": "/items", "params": {"color": "red", "size": "M"}}
    assert got == expected, f"expected {expected}, got {got}"
    got = parse_url("http://localhost/")
    assert got == {"scheme": "http", "host": "localhost", "path": "/", "params": {}}, f"got {got}"


def _test_ex3():
    assert get_status(BASE + "/status/200") == 200, "a 200 response should return 200"
    assert get_status(BASE + "/status/404") == 404, "404 should be returned, not raised"
    assert get_status(BASE + "/status/503") == 503, "503 should be returned, not raised"


def _test_ex4():
    data = get_json(BASE + "/json")
    assert data == {"name": "Ada", "languages": ["Python", "C"]}, f"got {data!r}"


def _test_ex5():
    got = post_json(BASE + "/echo", {"title": "Learn HTTP", "done": False})
    assert got is not None, "post_json should return (status, data)"
    status, data = got
    assert status == 201, f"the server answers 201 Created, got {status}"
    assert data["received"] == {"title": "Learn HTTP", "done": False}, "the server should receive your payload"
    assert data["content_type"] == "application/json", "send the header Content-Type: application/json"


def _test_ex6():
    assert fetch_text(BASE + "/slow?seconds=0", timeout=2) == "finally!", "a fast reply should return 'finally!'"
    start = time.perf_counter()
    assert fetch_text(BASE + "/slow?seconds=1", timeout=0.1) is None, "a slow reply should return None"
    assert time.perf_counter() - start < 0.8, "you should stop waiting after `timeout` seconds"


def _test_ex7():
    client = ApiClient(BASE, token="secret123")
    got = client.get("/secure", page=2)
    assert got == {"user": "ana", "params": {"page": "2"}}, f"got {got!r}"
    for path, token, status, message in [("/secure", "wrong", 401, "unauthorized"),
                                         ("/broken", "secret123", 500, "server exploded")]:
        try:
            ApiClient(BASE, token=token).get(path)
        except ApiError as error:
            assert getattr(error, "status", None) == status, f"ApiError.status should be {status}"
            assert getattr(error, "message", None) == message, f"ApiError.message should be {message!r}"
        else:
            raise AssertionError(f"GET {path} should raise ApiError({status}, {message!r})")


if __name__ == "__main__":
    _server = ThreadingHTTPServer(("127.0.0.1", 0), _TestApi)
    threading.Thread(target=_server.serve_forever, daemon=True).start()
    BASE = f"http://127.0.0.1:{_server.server_address[1]}"
    print("Day 46 - Self-check")
    print("-" * 40)
    try:
        results = [
            _check("Exercise 1 - Build a URL", _test_ex1),
            _check("Exercise 2 - Take a URL apart", _test_ex2),
            _check("Exercise 3 - Status codes", _test_ex3),
            _check("Exercise 4 - GET JSON", _test_ex4),
            _check("Exercise 5 - POST JSON", _test_ex5),
            _check("Exercise 6 - Timeouts", _test_ex6),
            _check("Exercise 7 - ApiClient", _test_ex7),
        ]
    finally:
        _server.shutdown()
        _server.server_close()
    passed = sum(results)
    print("-" * 40)
    print(f"{passed}/{len(results)} checks passed")
    if passed == len(results):
        print("All checks passed - great work! Compare with solutions.py for pro tips.")
    else:
        print("Keep going! Fix the [FAIL] items above, then run this file again.")
