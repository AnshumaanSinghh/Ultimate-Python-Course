"""
Day 46 - HTTP & APIs
====================

How to use this file
--------------------
1. Read it from top to bottom - every line is explained.
2. Run it:   python lesson.py
3. Change values, re-run, break things on purpose. That's how you learn!

Markers used in the comments
----------------------------
    # NOTE:     extra explanation for beginners
    # PRO TIP:  deeper insight for experienced developers
    # GOTCHA:   a common trap to avoid

No internet needed!
-------------------
This lesson starts its OWN tiny web API on your computer (in a background
thread), then talks to it with urllib - exactly like talking to a real API on
the internet. Set ONLINE = True to also try a real public API.
"""

import json
import socket
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ONLINE = False   # set to True to also call a real public API (needs internet)


def header(title):
    """Print a section divider."""
    print()
    print("=" * 60)
    print(title)
    print("=" * 60)


# =============================================================================
# THE SERVER SIDE - a tiny "to-do" JSON API
# =============================================================================
# NOTE: You don't need to write servers today - but seeing BOTH sides makes
#       HTTP click. A server receives a REQUEST and sends back a RESPONSE.

TODOS = {1: {"id": 1, "title": "Learn HTTP", "done": False}}   # our "database"


class TodoApiHandler(BaseHTTPRequestHandler):
    """Handles one HTTP request. The server calls do_GET / do_POST for us."""

    def send_json(self, status, data):
        """Send a response: status line, headers, then a JSON body."""
        body = json.dumps(data).encode("utf-8")   # str -> bytes (HTTP sends bytes)
        self.send_response(status)                # e.g. "HTTP/1.1 200 OK"
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()                        # blank line = headers finished
        self.wfile.write(body)                    # the body

    def do_GET(self):
        url = urllib.parse.urlparse(self.path)    # split path and ?query
        query = urllib.parse.parse_qs(url.query)  # "a=1&b=2" -> {"a": ["1"], "b": ["2"]}

        if url.path == "/todos":
            self.send_json(200, list(TODOS.values()))
        elif url.path.startswith("/todos/"):
            todo_id = url.path.rsplit("/", 1)[-1]
            if todo_id.isdigit() and int(todo_id) in TODOS:
                self.send_json(200, TODOS[int(todo_id)])
            else:
                self.send_json(404, {"error": f"todo {todo_id} not found"})
        elif url.path == "/echo":
            # Send back what the client sent us - great for learning.
            self.send_json(200, {
                "query": {key: values[0] for key, values in query.items()},
                "user_agent": self.headers.get("User-Agent"),
                "x_api_key": self.headers.get("X-Api-Key"),
            })
        elif url.path == "/slow":
            time.sleep(float(query.get("seconds", ["1"])[0]))   # a slow server
            try:
                self.send_json(200, {"message": "finally!"})
            except OSError:
                pass   # the client gave up and closed the connection
        else:
            self.send_json(404, {"error": "no such endpoint"})

    def do_POST(self):
        if self.path != "/todos":
            self.send_json(404, {"error": "no such endpoint"})
            return
        # Content-Length tells us how many bytes of body to read.
        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self.send_json(400, {"error": "body must be valid JSON"})
            return
        if "title" not in data:
            self.send_json(422, {"error": "'title' is required"})
            return
        new_id = max(TODOS) + 1
        TODOS[new_id] = {"id": new_id, "title": data["title"], "done": False}
        self.send_json(201, TODOS[new_id])        # 201 Created

    def log_message(self, format, *args):
        """Silence the default request logging so the lesson output stays clean."""


def start_server():
    """Start the API on a free port in a background thread. Returns the server."""
    # Port 0 = "operating system, please pick any free port for me".
    server = ThreadingHTTPServer(("127.0.0.1", 0), TodoApiHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


# =============================================================================
# 1. HTTP IN ONE MINUTE
# =============================================================================
def section_1_http_basics():
    header("1. HTTP in one minute")
    print("  A client sends a REQUEST:   METHOD  URL  headers  [body]")
    print("  The server sends a RESPONSE: STATUS CODE  headers  [body]")
    print()
    print("  Common methods: GET (read), POST (create), PUT/PATCH (update), DELETE")
    for code in (200, 201, 204, 301, 400, 401, 403, 404, 422, 500, 503):
        status = HTTPStatus(code)                 # the http module knows them all
        print(f"    {code} {status.phrase}")
    print("  2xx = success, 3xx = redirect, 4xx = YOUR mistake, 5xx = SERVER's mistake")


# =============================================================================
# 2. URLS AND QUERY STRINGS WITH urllib.parse
# =============================================================================
def section_2_urls():
    header("2. Taking URLs apart and building them")
    url = "https://api.example.com:8443/v1/search?q=python+tips&page=2#results"
    parts = urllib.parse.urlparse(url)
    print(f"  scheme:   {parts.scheme}")      # https
    print(f"  host:     {parts.hostname}")    # api.example.com
    print(f"  port:     {parts.port}")        # 8443
    print(f"  path:     {parts.path}")        # /v1/search
    print(f"  query:    {parts.query}")       # q=python+tips&page=2
    print(f"  fragment: {parts.fragment}")    # results (never sent to the server)

    # parse_qs turns the query string into a dict of LISTS (a key can repeat).
    print(f"  parse_qs: {urllib.parse.parse_qs(parts.query)}")

    # urlencode builds a query string and ESCAPES special characters for you.
    params = {"q": "fish & chips", "page": 1, "sort": "new"}
    query = urllib.parse.urlencode(params)
    print(f"  urlencode: {query}")             # q=fish+%26+chips&page=1&sort=new
    # GOTCHA: building URLs with f-strings (f"?q={text}") breaks when the text
    #         contains &, =, # or spaces. Always use urlencode.

    print(f"  quote('a b/c'):  {urllib.parse.quote('a b/c')}")     # for path pieces
    print(f"  urljoin: {urllib.parse.urljoin('https://site.com/api/', 'users/7')}")


# =============================================================================
# 3. A GET REQUEST WITH urllib.request
# =============================================================================
def section_3_get(base):
    header("3. GET - reading data")
    # urlopen sends the request and returns a response object.
    # Use it in a "with" block so the connection is always closed.
    with urllib.request.urlopen(f"{base}/todos", timeout=5) as response:
        print(f"  Status:        {response.status}")                       # 200
        print(f"  Content-Type:  {response.headers['Content-Type']}")
        raw = response.read()                 # the body, as BYTES
        print(f"  Raw body:      {raw[:60]!r}")
        todos = json.loads(raw)               # bytes/str of JSON -> Python objects
    print(f"  Parsed JSON:   {todos}")
    print(f"  First title:   {todos[0]['title']}")
    # NOTE: response.read() can only be called once - the data is consumed.


# =============================================================================
# 4. QUERY PARAMETERS AND CUSTOM HEADERS
# =============================================================================
def section_4_headers(base):
    header("4. Query parameters and headers")
    params = urllib.parse.urlencode({"city": "New Delhi", "units": "metric"})
    # A Request object lets us add HEADERS (extra info about the request).
    request = urllib.request.Request(
        f"{base}/echo?{params}",
        headers={
            "User-Agent": "python-course-demo/1.0",   # who is calling
            "X-Api-Key": "demo-key-123",              # many APIs want a key
            "Accept": "application/json",             # what we'd like back
        },
    )
    with urllib.request.urlopen(request, timeout=5) as response:
        echoed = json.load(response)    # json.load reads straight from the response
    print(f"  Server saw query:      {echoed['query']}")
    print(f"  Server saw User-Agent: {echoed['user_agent']}")
    print(f"  Server saw X-Api-Key:  {echoed['x_api_key']}")
    # GOTCHA: never hard-code real API keys in your code - read them from an
    #         environment variable: os.environ["MY_API_KEY"] (Day 48).


# =============================================================================
# 5. POST - SENDING JSON
# =============================================================================
def section_5_post(base):
    header("5. POST - sending JSON to create something")
    payload = {"title": "Build an API client"}
    request = urllib.request.Request(
        f"{base}/todos",
        data=json.dumps(payload).encode("utf-8"),        # body must be BYTES
        headers={"Content-Type": "application/json"},    # tell the server it's JSON
        method="POST",                                   # data= implies POST anyway
    )
    with urllib.request.urlopen(request, timeout=5) as response:
        created = json.load(response)
        print(f"  Status:  {response.status} {HTTPStatus(response.status).phrase}")
    print(f"  Created: {created}")


# =============================================================================
# 6. ERRORS: HTTPError, URLError AND TIMEOUTS
# =============================================================================
def find_closed_port():
    """Return a port number that nothing is listening on."""
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]   # the socket closes when the with ends


def section_6_errors(base):
    header("6. Errors - HTTPError, URLError and timeouts")

    # 4xx/5xx responses RAISE urllib.error.HTTPError.
    try:
        urllib.request.urlopen(f"{base}/todos/999", timeout=5)
    except urllib.error.HTTPError as error:
        # An HTTPError is ALSO a response: it has a status code and a body.
        body = json.loads(error.read())
        print(f"  HTTPError {error.code} {error.reason}: {body['error']}")

    # Invalid JSON -> the server answers 400 Bad Request.
    bad = urllib.request.Request(f"{base}/todos", data=b"not json", method="POST")
    try:
        urllib.request.urlopen(bad, timeout=5)
    except urllib.error.HTTPError as error:
        print(f"  HTTPError {error.code}: {json.loads(error.read())['error']}")

    # Can't connect at all (server down, wrong host...) -> URLError.
    try:
        urllib.request.urlopen(f"http://127.0.0.1:{find_closed_port()}/", timeout=3)
    except urllib.error.URLError as error:
        print(f"  URLError (could not connect): {type(error.reason).__name__}")
    # GOTCHA: HTTPError is a SUBCLASS of URLError - catch HTTPError FIRST.

    # A server that is too slow -> timeout.
    start = time.perf_counter()
    try:
        urllib.request.urlopen(f"{base}/slow?seconds=0.6", timeout=0.2)
    except (TimeoutError, urllib.error.URLError) as error:
        # Depending on WHEN the timeout hits, urllib raises TimeoutError or a
        # URLError wrapping it - so catch both.
        print(f"  Timed out after {time.perf_counter() - start:.1f} s ({type(error).__name__})")
    # GOTCHA: without timeout=..., urlopen can wait FOREVER on a stuck server.


# =============================================================================
# 7. PUTTING IT TOGETHER: A REUSABLE get_json HELPER
# =============================================================================
def get_json(url, params=None, headers=None, timeout=5):
    """GET `url` and return the decoded JSON body.

    Raises RuntimeError with a friendly message for HTTP or network errors.
    """
    if params:
        url = f"{url}?{urllib.parse.urlencode(params)}"
    request = urllib.request.Request(url, headers=headers or {})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:              # the server said no
        raise RuntimeError(f"HTTP {error.code} for {url}") from error
    except urllib.error.URLError as error:               # couldn't reach it
        raise RuntimeError(f"network problem: {error.reason}") from error


def section_7_helper(base):
    header("7. A reusable get_json() helper")
    print(f"  {get_json(base + '/todos/1')}")
    print(f"  {get_json(base + '/echo', params={'lang': 'python'})['query']}")
    try:
        get_json(base + "/nope")
    except RuntimeError as error:
        print(f"  Friendly error: {error}")


# =============================================================================
# 8. PRO CORNER
# =============================================================================
def section_8_pro_corner(base):
    header("8. Pro corner")

    # urllib is built on http.client - the lower-level HTTP/1.1 client.
    import http.client
    parts = urllib.parse.urlparse(base)
    conn = http.client.HTTPConnection(parts.hostname, parts.port, timeout=5)
    # One connection, several requests (HTTP keep-alive) - faster than
    # reconnecting every time. The requests/httpx libraries do this for you.
    for path in ("/todos/1", "/todos/2"):
        conn.request("GET", path)
        response = conn.getresponse()
        response.read()                    # must read the body before reusing
        print(f"  http.client GET {path} -> {response.status}")
    conn.close()

    # HTTPStatus is an IntEnum - readable code without magic numbers.
    print(f"  HTTPStatus.NOT_FOUND == 404: {HTTPStatus.NOT_FOUND == 404}")

    # Idempotency: GET, PUT and DELETE can be safely retried; POST may create
    # a duplicate. That's why retry logic usually only retries "safe" methods.
    print("  Safe to retry: GET, HEAD, PUT, DELETE.  Careful: POST, PATCH")

    if ONLINE:
        # A real public API. HTTPS certificates are verified by default.
        try:
            data = get_json(
                "https://api.github.com/repos/python/cpython",
                headers={"User-Agent": "python-course-demo"},
                timeout=10,
            )
            print(f"  python/cpython has {data['stargazers_count']:,} stars on GitHub")
        except RuntimeError as error:
            print(f"  Online demo failed: {error}")
    else:
        print("  (Set ONLINE = True at the top to call a real public API.)")


# =============================================================================
# RECAP
# =============================================================================
def recap():
    header("Recap - today you learned:")
    print("- HTTP = request (method, URL, headers, body) + response (status, headers, body)")
    print("- urllib.parse: urlparse, parse_qs, urlencode, quote, urljoin")
    print("- urllib.request.urlopen(Request(...), timeout=...) inside a with block")
    print("- Send JSON: data=json.dumps(obj).encode(), Content-Type: application/json")
    print("- Handle HTTPError (4xx/5xx) before URLError (network), and ALWAYS set a timeout")
    print("\nNext up: Day 47 - Databases with SQLite. See you there!")


def main():
    server = start_server()
    host, port = server.server_address[:2]
    base = f"http://{host}:{port}"
    print(f"Local demo API running at {base}")
    try:
        section_1_http_basics()
        section_2_urls()
        section_3_get(base)
        section_4_headers(base)
        section_5_post(base)
        section_6_errors(base)
        section_7_helper(base)
        section_8_pro_corner(base)
    finally:
        # Always stop the server, even if a section crashed.
        server.shutdown()        # stop serve_forever()
        server.server_close()    # release the port
    recap()


if __name__ == "__main__":
    main()
