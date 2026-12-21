from urllib import response

import requests
from datetime import timedelta


BASE_URL = "https://jsonplaceholder.typicode.com"

def format_request_body(body):
    if body is None:
        return "(none)"
    if isinstance(body, bytes):
        return body.decode("utf-8")
    return str(body)

def print_request_anatomy(method, endpoint, payload=None):
    url = f"{BASE_URL}{endpoint}"
    response = requests.request(method=method, url=url, json=payload, timeout=10)
    req = response.request
    elapsed_ms = response.elapsed.total_seconds() * 1000

    print("="*60)
    print(f"REQUEST: {req.method} {req.url}")

    print(f"\nRequest Headers:")
    for key, value in req.headers.items():
        print(f"\t{key}: {value}")
    print(f"\nRequest Body:\n {format_request_body(req.body)}")

    print(f"\nSTATUS: {response.status_code} {response.reason}")
    print("\nKey Response Headers:")
    print(f"  Content-Type:   {response.headers.get('Content-Type', 'N/A')}")
    print(f"  Content-Length: {response.headers.get('Content-Length', 'N/A')}")
    print(f"\nResponse Body:\n{response.text}")
    print(f"\nElapsed Time: {elapsed_ms:.2f} ms")
    print("=" * 60)
    print()

if __name__ == "__main__":
    # 1. GET a specific user
    print_request_anatomy("GET", "/users/1")
    # 2. POST a new post
    new_post = {
        "title": "Learning Request Anatomy",
        "body": "Inspecting full HTTP requests and responses in Python.",
        "userId": 1,
    }
    print_request_anatomy("POST", "/posts", payload=new_post)
    # 3. PATCH a post's title
    title_update = {"title": "Updated Post Title"}
    print_request_anatomy("PATCH", "/posts/1", payload=title_update)
