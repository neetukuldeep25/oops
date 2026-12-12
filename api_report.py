import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Task 1: Get all users
response = requests.get(f"{BASE_URL}/users")

response.raise_for_status()

users = response.json()

print("Users:", len(users))


# Task 2: Get posts of user 1 using params
params = {
    "userId": 1
}

response = requests.get(
    f"{BASE_URL}/posts",
    params=params
)

response.raise_for_status()

posts = response.json()

print("Posts by user 1:", len(posts))


# Task 3: Create a new post using POST
new_post = {
    "title": "HTTP report",
    "body": "Done",
    "userId": 1
}

response = requests.post(
    f"{BASE_URL}/posts",
    json=new_post
)

response.raise_for_status()

created_post = response.json()

print("Created:", response.status_code)
print("New ID:", created_post["id"])


# Task 4: Request user 99 and handle error
try:
    response = requests.get(f"{BASE_URL}/users/99")

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("User 99 not found")


    # Save report dictionary
report = {
    "users": users,
    "posts_by_user_1": posts
}

print("Report:", report)