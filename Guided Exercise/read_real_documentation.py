import requests
import datetime


# Find the right endpoint

# GitHub's API Documentation tells us:
# Endpoint: GET /users/{username}
# Base URL: https://api.github.com
# Authentication: Optional for public data
# Rate Limit: 60 requests/hour (unauthenticated)

# Let's use it

response = requests.get(
    "https://api.github.com",
    headers={"Accept": "application/vnd.github.v3+json"})

user = response.json()
print(f"Name: {user['name']}")
print(f"Public repos: {user['public_repos']}")
print(f"Followers: {user['followers']}")
print(f"Account created: {user['created_at']}")


# Use query parameters from the docs

# GitHub docs for "List repositories for a user"
# GET /users/{username}/repos
# Query params: type, sort, direction, per_page, page

response = requests.get(
    "https://api.github.com/users/octocat/repos",
    params={"sort": "updated", "per_page": 5, "direction": "desc"},
    headers={"Accept": "application/vnd.github.v3+json"})

repos = response.json()
print(f"Showing {len(repos)} repos")
for repo in repos:
    print(f"  {repo['name']}")
    print(f"    Language: {repo.get('language', 'Not specified')}")
    print(f"    Stars: {repo['stargazers_count']}")
    print(f"    Updated: {repo['updated_at'][:10]}")
    print()

# Check Rate Limits Via Headers
response = requests.get("https://api.github.com/users/octocat",
    headers={"Accept": "application/vnd.github.v3+json"})

print("=== GitHub API Rate Limits ===")
print(f"Limit:     {response.headers.get('X-RateLimit-Limit', 'N/A')}")
print(f"Remaining: {response.headers.get('X-RateLimit-Remaining', 'N/A')}")
print(f"Reset:     {response.headers.get('X-RateLimit-Reset', 'N/A')}")

# Convert the reset timestamp to a readable time

reset_timestamp = response.headers.get('X-RateLimit-Reset')
if reset_timestamp:
    reset_time = datetime.datetime.fromtimestamp(int(reset_timestamp))
    print(f"Resets at:  {reset_time.strftime('%H:%M:%S')}")

