
import requests
import os
base_url = "https://api.github.com"

def build_url(base_url, endpoint ):
    full_url = (f"{base_url.rstrip('/')}/{endpoint.lstrip('/')}")
    print(f"Checking {full_url}")
    return full_url

def make_unauth_requests(full_url):
    try:
        response = requests.get(full_url, timeout=10)
        return response
    except requests.exceptions.RequestException as error:
        print(error)
        return None

def create_auth_headers(api_key, auth_type):
    new_auth_type = auth_type.strip().lower()
    if new_auth_type == "api-key":
        return {"X-Api-Key": api_key}
    elif new_auth_type == "bearer":
        return {"Authorization": f"Bearer {api_key}"}
    else:
        raise ValueError(f"Invalid auth type {new_auth_type}")

if __name__ == "__main__":
    for endpoint in ["/user", "/users/octocat"]:
        full_url = build_url(base_url, endpoint)
        response = make_unauth_requests(full_url)
        if response is not None:
            print(f"{full_url} -> Status: {response.status_code}")
    api_key = os.getenv("API_KEY", "demo-key-123")
    for auth_type in ["bearer", "api-key", "invalid"]:
        try:
            print(create_auth_headers(api_key, auth_type))
        except ValueError as error:
            print(error)






