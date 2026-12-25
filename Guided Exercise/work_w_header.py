import requests

BASE_URL = "https://jsonplaceholder.typicode.com/"

response = requests.get("https://jsonplaceholder.typicode.com/posts/1",
    headers={"accept": "application/json",
    "X-Custom-Header": 'module-4-demo'})

print("===Headers We Sent===")
for key, value in response.headers.items():
    print(f"{key}: {value}")


response = requests.get("https://jsonplaceholder.typicode.com/posts")
print("===Headers We Sent===")
for key, value in response.headers.items():
    print(f"{key}: {value}")

print(f"\nContent-Type: {response.headers['Content-Type']}")
print(f"\nContent-Length: {response.headers.get('Content-Length', 'Not specified')}")

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

content_type = response.headers.get('Content-Type', "")

if "application/json" in content_type:
    data = response.json()
    print(f"Got JSON: {data['title'][:40]}...")
elif "text/html" in content_type:
    print(f"Got HTML: {response.text[:100]}...")
else:
    print(f"Got UNKNOWN CONTENT_TYPE: {content_type}")
    print(f"RAW CONTENT: {response.content[:100]}...")

response = requests.post("https://jsonplaceholder.typicode.com/posts",
    json={"title":"Auto Content-Type",
    "body": "Easy way", "userId" : 1})

print(f"Method 1 Content-Type: {response.request.headers['Content-Type']}")

response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    data=json.dumps({"title": "Manual Content-Type", "body": "Hard way", "userId": 1}),
    headers={"Content-Type": "application/json"}
)
print(f"Method 2 Content-Type: {response.request.headers['Content-Type']}")