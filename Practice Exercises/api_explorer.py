import requests

response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
response.raise_for_status()
users = response.json()
for user in users:
    print(f"{user['name']} {user['email']}")

print(f"Status: {response.status_code}")
print(f"Items returned: {len(response.json())}")

filters = {"userId": "3"}
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params=filters,
    timeout=10
)
response.raise_for_status()
print(response.url)
print(f"Status: {response.status_code}")
print(f"Items returned: {len(response.json())}")

response = requests.get("https://jsonplaceholder.typicode.com/comments",params={"postId": 1},timeout=10)
response.raise_for_status()
print(response.url)
print(f"Status: {response.status_code}")
print(f"Items returned: {len(response.json())}")

new_post = {
    "title": "New Post",
    "body": "This is a new post",
    "userId": 1,
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post,
    timeout=10
)
response.raise_for_status()
print(f"Create Status: {response.status_code}")
created = response.json()
print(created['id'])
print(created['userId'])
print(created['title'])
print(created['body'])

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.patch(url, json={"title":"replacement_posts"}, timeout=10)
response.raise_for_status()
print(f"Updated status: {response.status_code}")
updated = response.json()
print(updated['title'])




