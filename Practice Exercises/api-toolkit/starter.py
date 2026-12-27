"""
Exercise: Build Your API Testing Toolkit (Python portion)
Module 4 — REST API Fundamentals
Lesson 10 — Practice Exercise
Estimated time: 40 minutes

Objective: Build a reusable API client class following the base class + subclass pattern.
"""

import requests
from typing import Dict, Optional


# ============================================================
# TODO: Implement the APIClient base class
# It should:
# - Accept base_url and optional default_headers in __init__
# - Use requests.Session() for connection reuse
# - Have get(), post(), patch(), delete() methods
# - Each method should prepend base_url to the path
# - Each method should call response.raise_for_status()
# ============================================================
class APIClient:
    """Common HTTP behavior shared by API-specific clients."""

    def __init__(
        self,
        base_url: str,
        default_headers: Optional[Dict[str, str]] = None,
    ):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update(default_headers or {})

    def url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        response = self.session.request(method, self.url(path), **kwargs)
        response.raise_for_status()
        return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self.request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.request("DELETE", path, **kwargs)


# ============================================================
# TODO: Implement JSONPlaceholderClient extending APIClient
# ============================================================
class JSONPlaceholderClient(APIClient):
    """Client for https://jsonplaceholder.typicode.com"""

    def __init__(self):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            default_headers={"Accept": "application/json"},
        )

    def get_user(self, user_id: int) -> dict:
        """Fetch a single user by ID."""
        response = self.get(f"/users/{user_id}")
        return response.json()

    def get_user_posts(self, user_id: int) -> list:
        """Fetch all posts for a specific user."""
        response = self.get(f"/users/{user_id}/posts")
        return response.json()

    def create_post(self, user_id: int, title: str, body: str) -> dict:
        response = self.post("/posts",
        json={"title": title, "body": body, "userid": user_id})
        return response.json()

    def search_posts(self, query: str) -> list:
        """ Client-side filter: fetch all posts and return those whose title contains `query`
        (case-insensitive)."""
        response = self.get(f"/posts?query={query}")
        return response.json()


# ============================================================
# Demo (runs when you execute this file)
# ============================================================
if __name__ == "__main__":
    client = JSONPlaceholderClient()
    try:
        print("1. User 5 profile:")
        user = client.get_user(5)
        print(f"   Name:  {user['name']}")
        print(f"   Email: {user['email']}")
        print(f"   City:  {user['address']['city']}")
        print("\n2. User 5's posts:")
        posts = client.get_user_posts(5)
        print(f"   Count: {len(posts)}")
        if posts:
            print(f"   First title: {posts[0]['title']}")
        print("\n3. Create a new post:")
        new_post = client.create_post(
            5,
            "My Test Post",
            "This post was created from Python.",
        )
        print(f"   ID: {new_post['id']}")
        print(f"   Title: {new_post['title']}")
        print("\n4. Search posts for 'qui':")
        matches = client.search_posts("qui")
        print(f"   Count: {len(matches)}")
        for post in matches[:3]:
            print(f"   {post['title']}")
    finally:
        client.session.close()

    # Expected output:
    # 1. User 5 profile:
    #    Name:  Chelsey Dietrich
    #    Email: Lucio_Hettinger@annie.ca
    #    City:  Roscoeview
    # ...
