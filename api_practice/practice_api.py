import requests

r = requests.get('https://httpbin.org/image')
with open('image.png', 'wb') as f:
	f.write(r.image)

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print("Status:", response.status_code)
print("Content-Type", response.headers.get("Content-Type"))

data = response.json()
print("New Post", data["post"])

url = "https://reqres.in/api/users"
params = {"page":2}

response = requests.get(url, params=params)
print("Final URL", response.url)

response.raise_for_status()

data = response.json()
print("Page", data["page"])

for user in data["data"]:
    print(user["email"]

api_url = "https://jsonplaceholder.typicode.com/todos/1" 
response = requests.get(api_url)
response.json()
response.status_code
response.headers["Content-Type"]

print(response.json())
print(response.status_code)
print(response.headers["Content-Type"])
