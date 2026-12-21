import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Borrowed from the Guided Exercise...Thanks!!!
def describe_status(code):
    """Returns a human-readable description of a status code."""
    descriptions = {
        200: "OK — Request succeeded",
        201: "Created — New resource created successfully",
        204: "No Content — Success, but nothing to return",
        301: "Moved Permanently — Resource has a new URL",
        400: "Bad Request — Your request has an error",
        401: "Unauthorized — Authentication required",
        403: "Forbidden — You don't have permission",
        404: "Not Found — Resource doesn't exist",
        405: "Method Not Allowed — Wrong HTTP method for this resource",
        422: "Unprocessable Entity — Data validation failed",
        429: "Too Many Requests — Rate limit exceeded",
        500: "Internal Server Error — Server broke",
        502: "Bad Gateway — Upstream server error",
        503: "Service Unavailable — Server is down",
    }
    return descriptions.get(code, "Unknown Status Code")


def http_method(method, endpoint, payload=None):
    """This function handles GET, POST, & DELETE requests"""
    print(f"{method} {endpoint}")
    if method == "GET":
        response = requests.get(f"{BASE_URL}{endpoint}", timeout=10)
    elif method == "POST":
        response = requests.post(f"{BASE_URL}{endpoint}",json=payload, timeout=10)
    else:
        response = requests.delete(f"{BASE_URL}{endpoint}", timeout=10)

    if 200 <= response.status_code <= 299:
        print(f"Status: {response.status_code}(Success)")
    elif 300 <= response.status_code <= 399:
        print(f"Status: {response.status_code}(Redirect)")
    elif 400 <= response.status_code <= 499:
        print(f"Status: {response.status_code}(Client-Error)")
    elif 500 <= response.status_code <= 599:
        print(f"Status: {response.status_code}(Server-Error)")
    else:
        print(f"Status: {response.status_code}(Unknown)")
    description = describe_status(response.status_code)
    print(f"Description: {description}")

BASE_URL = "https://jsonplaceholder.typicode.com"

new_post = {
    "title": "Status Detective Test",
    "body": "Testing POST request to JSONPlaceholder",
    "userId": 1,
}

if __name__ == "__main__":
    http_method("GET", "/posts/1")
    print("-"*25)
    http_method("GET", "/posts/99999")
    print("-"*25)
    http_method("POST", "/posts", payload=new_post)
    print("-"*25)
    http_method("DELETE", "/posts/1")
    print("-"*25)
    http_method("GET", "/invalidendpoint")
    print("-"*25)
    http_method("GET", "/users/1/todos")
