import requests

BASE_URL = "http://127.0.0.1:8000"

# Test 1: Get all events
response = requests.get(f"{BASE_URL}/events/")
print("All Events:", response.status_code, response.json())

# Test 2: Get Monday events
response = requests.get(f"{BASE_URL}/events/monday")
print("Monday Events:", response.status_code, response.json())

# Test 3: Get Wednesday events
response = requests.get(f"{BASE_URL}/events/WEDNESDAY")
print("Wednesday Events:", response.status_code, response.json())

# Test 4: Get Friday events
response = requests.get(f"{BASE_URL}/events/friday")
print("Friday Events:", response.status_code, response.json())
