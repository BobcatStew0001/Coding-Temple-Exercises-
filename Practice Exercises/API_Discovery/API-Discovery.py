import requests

BASE_URL = "https://pokeapi.co/api/v2/"


def get_resource(endpoint, params=None):
    """Request a PokeAPI endpoint, with optional query parameters."""
    response = requests.get(BASE_URL + endpoint, params=params, timeout=10)
    response.raise_for_status()
    print("Requested:", response.url)  # shows the full URL requests built
    return response.json()


def show_page(data):
    """Print the paging info and the names on this page."""
    print("Count:", data["count"])
    print("Next:", data["next"])
    print("Previous:", data["previous"])
    print("Names:", [item["name"] for item in data["results"]])


print("\nTest 1: page size of 5")
show_page(get_resource("pokemon", {"limit": 5}))

print("\nTest 2: second page of 5")
show_page(get_resource("pokemon", {"limit": 5, "offset": 5}))

print("\nTest 3: search by name")
show_page(get_resource("pokemon", {"name": "char"}))

print("\nCheck 1: partial name")
try:
    get_resource("pokemon/char")
except requests.HTTPError as error:
    print("Failed with status:", error.response.status_code)


print("\nCheck 2: filter by type")
fire = get_resource("type/fire")
print("Keys:", list(fire.keys()))
first_entry = fire["pokemon"][0]
print("Entry shape:", first_entry)
fire_names = [entry["pokemon"]["name"] for entry in fire["pokemon"]]
print(len(fire_names), "Fire Pokemon, first five:", fire_names[:5])


print("\nCheck 3: shape of one Pokemon")
pikachu = get_resource("pokemon/25")
for key, value in pikachu.items():
    if isinstance(value, list):
        kind = f"list of {len(value)}"
    elif isinstance(value, dict):
        kind = "object (has url)" if "url" in value else "object"
    else:
        kind = f"plain value: {value}"
    print(f"{key}: {kind}")