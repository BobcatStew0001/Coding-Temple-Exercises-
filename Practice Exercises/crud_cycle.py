import requests

BASE = "https://jsonplaceholder.typicode.com"
new_todo = {
    "title": "Complete Module 4",
    "completed": False,
    "userId": 1
}
# -------------Create---------------
response = requests.post(f"{BASE}/todos", json=new_todo)
print(f"POST /todos")
print(f"Status: {response.status_code}")
if response.status_code == 201:
    created = response.json()
    todo_id = created["id"]
    print(f"Created todo with ID {todo_id}: '{created['title']}'")
else:
    print("Create failed. Stopping.")
    raise SystemExit
print()

# ---------------Read---------------
response = requests.get(f"{BASE}/todos/{todo_id}")
print(f"GET /todos/{todo_id}")
print(f"Status: {response.status_code}")
if response.status_code == 200:
    todo = response.json()
    print(f"Found todo:{todo['title'][:50]}...")
else:
    print("JSON Placeholder doesn't save data.")
print()

# ------------Update-----------------
response = requests.patch(f"{BASE}/todos/{todo_id}", json={"completed": True})
print(f"PATCH /todos/{todo_id}")
print(f"Status: {response.status_code}")
if response.status_code == 200:
    result = response.json()
    print(f"ToDo Status: {result['completed']}")
else:
    print("Update Failed. The server has no record of that ID.")
print()

# ------------Read Again-------------
response = requests.get(f"{BASE}/todos/{todo_id}")
print("Step 4: READ AGAIN")
print(f"GET /todos/{todo_id}")
print(f"Status: {response.status_code}")
if response.status_code == 200:
    todo = response.json()
    print(f"Verified: completed is {todo['completed']}")
else:
    print("Todo not found. The update can't be verified because nothing was saved.")
print()

# -----------------Delete-----------------

response = requests.delete(f"{BASE}/todos/{todo_id}")
print(f"DELETE /todos/{todo_id}")
print(f"Status: {response.status_code}")
if response.status_code == 200:
    print("Item Deleted")
else:
    print("Item not Deleted The server has no record of that ID.")
print()


# -------------------Verify-------------------
response = requests.get(f"{BASE}/todos/{todo_id}")
print("Step 6: VERIFY")
print(f"GET /todos/{todo_id}")
print(f"Status: {response.status_code}")
if response.status_code == 404:
    print("Confirmed: the todo no longer exists.")
else:
    print("Todo still exists. The delete didn't take effect.")
print()
