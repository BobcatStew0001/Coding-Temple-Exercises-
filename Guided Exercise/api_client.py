from typing import Dict, List, Optional

import requests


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

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def _request(self, method: str, path: str, **kwargs) -> requests.Response:
        response = self.session.request(method, self._url(path), **kwargs)
        response.raise_for_status()
        return response

    def get(self, path: str, **kwargs) -> requests.Response:
        return self._request("GET", path, **kwargs)

    def post(self, path: str, **kwargs) -> requests.Response:
        return self._request("POST", path, **kwargs)

    def patch(self, path: str, **kwargs) -> requests.Response:
        return self._request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self._request("DELETE", path, **kwargs)


class TodoClient(APIClient):
    """Convenience methods for JSONPlaceholder todos and posts."""

    def __init__(self):
        super().__init__(
            "https://jsonplaceholder.typicode.com",
            default_headers={"Accept": "application/json"},
        )

    def get_user_todos(self, user_id: int) -> List[Dict]:
        response = self.get("/todos", params={"userId": user_id})
        return response.json()

    def find_incomplete_todos(self, user_id: int) -> List[Dict]:
        todos = self.get_user_todos(user_id)
        return [todo for todo in todos if not todo["completed"]]

    def get_post(self, post_id: int) -> Dict:
        response = self.get(f"/posts/{post_id}")
        return response.json()


def main() -> None:
    client = TodoClient()
    try:
        todos = client.get_user_todos(3)
        incomplete = client.find_incomplete_todos(3)
        post = client.get_post(1)

        print(f"User 3 has {len(todos)} todos")
        print(f"{len(incomplete)} of those todos are incomplete")
        print(f"Post 1 title: {post['title']}")

        response = client.post(
            "/posts",
            json={
                "title": "An example post",
                "body": "Created with requests",
                "userId": 3,
            },
        )
        created_post = response.json()
        print(f"POST status: {response.status_code}")
        print(f"Simulated post ID: {created_post['id']}")
    finally:
        client.session.close()


if __name__ == "__main__":
    main()
