"""
Day 46 - Solutions
==================

Try every exercise yourself BEFORE reading these. Struggling a little is
where the learning happens.

Each solution explains WHY it works. Look for "PRO VERSION" notes that show
an alternative an experienced developer might write.

Run this file to confirm every solution passes:   python solutions.py
(It starts the same small local test API as exercises.py.)
"""

import json
import urllib.error
import urllib.parse
import urllib.request


# -----------------------------------------------------------------------------
# Exercise 1 🟢 - Build a URL with query parameters
# -----------------------------------------------------------------------------
def build_url(base, path, params=None):
    """Join base and path with one "/" and add an encoded query string."""
    # rstrip/lstrip remove any slashes at the join point, then we add exactly one.
    url = base.rstrip("/") + "/" + path.lstrip("/")
    if params:
        # urlencode escapes special characters: spaces -> +, & -> %26, etc.
        url += "?" + urllib.parse.urlencode(params)
    return url

    # GOTCHA: urllib.parse.urljoin("https://site.com/api", "users") gives
    #         "https://site.com/users" - it REPLACES the last path segment
    #         unless the base ends with "/". Handy, but surprising.


# -----------------------------------------------------------------------------
# Exercise 2 🟢 - Take a URL apart
# -----------------------------------------------------------------------------
def parse_url(url):
    """Return the scheme, host, path and (single-valued) params of a URL."""
    parts = urllib.parse.urlparse(url)
    # parse_qs returns LISTS because a key may repeat (?tag=a&tag=b).
    # We keep just the first value of each, as the exercise asks.
    params = {key: values[0] for key, values in urllib.parse.parse_qs(parts.query).items()}
    return {"scheme": parts.scheme, "host": parts.hostname, "path": parts.path, "params": params}

    # PRO VERSION: dict(urllib.parse.parse_qsl(parts.query)) also gives single
    #              values - it returns a list of (key, value) pairs, and dict()
    #              keeps the LAST value for repeated keys.


# -----------------------------------------------------------------------------
# Exercise 3 🟢 - Get the status code (even for errors)
# -----------------------------------------------------------------------------
def get_status(url):
    """Return the status code of a GET request, including error codes."""
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.status
    except urllib.error.HTTPError as error:
        # urllib RAISES for 4xx/5xx, but the HTTPError carries the code.
        return error.code


# -----------------------------------------------------------------------------
# Exercise 4 🟢 - GET JSON
# -----------------------------------------------------------------------------
def get_json(url):
    """GET `url` and return the decoded JSON body."""
    with urllib.request.urlopen(url, timeout=5) as response:
        # json.load reads the bytes from the response and decodes them
        # (JSON is UTF-8 by definition).
        return json.load(response)


# -----------------------------------------------------------------------------
# Exercise 5 🟡 - POST JSON
# -----------------------------------------------------------------------------
def post_json(url, payload):
    """POST `payload` as JSON; return (status_code, decoded_json)."""
    request = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),        # dict -> JSON str -> bytes
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=5) as response:
        return response.status, json.load(response)


# -----------------------------------------------------------------------------
# Exercise 6 🟡 - Timeouts
# -----------------------------------------------------------------------------
def fetch_text(url, timeout):
    """Return the body as text, or None if the server is too slow."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            # .read() gives bytes; .decode() turns them into a str.
            return response.read().decode("utf-8")
    except TimeoutError:
        # The timeout hit while WAITING FOR THE RESPONSE.
        return None
    except urllib.error.URLError as error:
        # The timeout hit while CONNECTING - urllib wraps it in a URLError.
        if isinstance(error.reason, TimeoutError):
            return None
        raise   # any other network problem is a real error - don't hide it

    # NOTE: on Python 3.10+, socket.timeout is just another name for TimeoutError.
    # PRO TIP: decode with the charset the server declares when there is one:
    #          response.headers.get_content_charset("utf-8")


# -----------------------------------------------------------------------------
# Exercise 7 🔴 - An API client class with auth and custom errors
# -----------------------------------------------------------------------------
class ApiError(Exception):
    """Raised when the API answers with an error status."""

    def __init__(self, status, message):
        # Passing a string to Exception.__init__ makes str(error) readable.
        super().__init__(f"{status}: {message}")
        self.status = status
        self.message = message


class ApiClient:
    """A small reusable client for one API."""

    def __init__(self, base_url, token, timeout=5):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        # Headers sent with EVERY request - set them up once.
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Accept": "application/json",
            "User-Agent": "python-course-client/1.0",
        }

    def get(self, path, **params):
        """GET base_url + path and return JSON, or raise ApiError."""
        url = self.base_url + "/" + path.lstrip("/")
        if params:
            url += "?" + urllib.parse.urlencode(params)
        request = urllib.request.Request(url, headers=self.headers)
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            # Error responses have bodies too - many APIs explain the problem.
            try:
                message = json.load(error).get("error", error.reason)
            except (json.JSONDecodeError, AttributeError):
                message = error.reason      # body wasn't JSON (or wasn't a dict)
            # "from error" keeps the original exception attached for debugging.
            raise ApiError(error.code, message) from error

    # PRO VERSION: a production client would also
    #   - reuse connections (http.client / requests.Session / httpx.Client)
    #   - retry 429/503 responses with backoff, honouring Retry-After
    #   - raise different subclasses (NotFound, Unauthorized...) so callers
    #     can catch exactly what they care about
    #   - add post/put/delete methods sharing one private _request() helper


# =============================================================================
# SELF-CHECK - proves every solution above passes.
# (A tiny test runner plus a small local API for the functions to call.)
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
    print("Day 46 - Self-check (solutions)")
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
        print("All solutions pass.")
    else:
        print("Some solutions failed - this file needs fixing!")
