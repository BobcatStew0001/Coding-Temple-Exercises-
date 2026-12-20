import requests
import json



# Get Post
response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

print(f"GET /posts/1")
print(f"Status: {response.status_code}")
post = response.json()
print(f"Title: {post['title'][:50]}...")
print()


# New Post

new_post = {
    "title": "My First API Post",
    "body": "My First API Post",
    "userId": 1,

}

response = requests.post("https://jsonplaceholder.typicode.com/posts/1", json=new_post)

print(f"POST /posts")
print(f"Status: {response.status_code}")  # 201 = Created
created = response.json()
print(f"Created post with ID: {created['id']}")
print(f"Title: {created['title']}")
print()


# Put
updated_post = {
    "id": 1,
    "title": "Completely New Title",
    "body": "This body has been entirely replaced.",
    "userId": 1
}



response = requests.put(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=updated_post
)

print(f"PUT /posts/1")
print(f"Status: {response.status_code}")
result = response.json()
print(f"Updated title: {result['title']}")
print()


# Patch

partial_update = {
    "title": "Only the Title Changed"
}

response = requests.patch(
    "https://jsonplaceholder.typicode.com/posts/1",
    json=partial_update
)

print(f"PATCH /posts/1")
print(f"Status: {response.status_code}")
result = response.json()
print(f"Updated title: {result['title']}")
print(f"Body unchanged: {result['body'][:40]}...")  # Original body preserved
print()

# Delete

response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")

print(f"DELETE /posts/1")
print(f"Status: {response.status_code}")
print()



