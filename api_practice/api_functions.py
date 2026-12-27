import requests

url = 'https://api.github.com'
endpoint = '/search/repositories'
params = {'q':'org:google', 'sort':'stars', 'order':'desc', 'per_page': 3}
full_url = url + endpoint

def get_stars(full_url, params):
	response = requests.get(full_url, params=params, headers={'Accept': 'application/vnd.github+json'}, timeout= 10)
	response.raise_for_status()
	data = response.json()
	for item in data['items']:
		print(item['name'])
		print(item['description'])
		print(item['stargazers_count'])
		print(item['language'])
	print("Remaining Rate Limit", response.headers['X-RateLimit-Remaining'])


get_stars(full_url, params)