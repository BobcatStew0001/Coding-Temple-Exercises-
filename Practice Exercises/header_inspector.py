import requests
import json

CACHE_HEADERS = {
    "cache-control",
    "etag",
    "expires",
    "age",
    "last-modified",
    "pragma",
    "vary",
    "cf-cache-status",
}
GET_ENDPOINTS = [
    "https://jsonplaceholder.typicode.com/posts/1",
    "https://jsonplaceholder.typicode.com/users/1",
    "https://httpbin.org/get",
]



def get_request(url, timeout=10):
    try:
        response = requests.get(url, timeout=timeout)
    except requests.RequestException as error:
        print(f"GET {url} failed: {error}\n")
        return

    headers = response.headers

    content_type = headers.get("Content-Type", "Not Specified")
    content_length = headers.get("Content-Length", "Not Specified")

    cache_found = {k: v for k, v in headers.items() if k.lower() in CACHE_HEADERS}

    rate_limit_found = {
        k: v
        for k, v in headers.items()
        if "ratelimit" in k.lower() or "rate-limit" in k.lower() or k.lower() == "retry-after"
    }
    # 5: Total number of response headers
    total_headers = len(headers)
    print(f"=== GET {url} ({response.status_code}) ===")
    print(f"Content-Type: {content_type}")
    print(f"Content-Length: {content_length}")
    print(f"Caching headers present: {bool(cache_found)}")
    if cache_found:
        for k, v in cache_found.items():
            print(f"  - {k}: {v}")
    print(f"Rate-limiting headers: {rate_limit_found if rate_limit_found else 'None'}")
    print(f"Total response headers: {total_headers}\n")
def send_custom_post(timeout=10):
    """Send a POST with JSON data and custom headers to httpbin.org."""
    url = "https://httpbin.org/post"
    custom_headers = {
        "X-Student-Name": "Zach Brown",
        "X-Custom-Source": "header_inspector.py",
    }
    payload = {
        "course": "Coding Temple AI Software Engineering",
        "exercise": "Header Inspector",
    }
    try:
        response = requests.post(url, json=payload, headers=custom_headers, timeout=timeout)
    except requests.RequestException as err:
        print(f"POST {url} failed: {err}\n")
        return
    print(f"=== POST {url} ({response.status_code}) ===")
    print(json.dumps(response.json(), indent=2))

if __name__ == "__main__":
    for endpoint in GET_ENDPOINTS:
       get_request(endpoint)


    send_custom_post()