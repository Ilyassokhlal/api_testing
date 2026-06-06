import requests


# Getting all users and printing their names and emails
response = requests.get("https://jsonplaceholder.typicode.com/users")

print(f"Status Code: {response.status_code}")

users = response.json()
print(f"\nThere are {len(users)} users: ")
for user in users:
    print(f"User's name: {user['name']}    | Email: {user['email']}")



# Getting all posts by user#3 (query parameters)
response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"userId": 3})

print(f"\nStatus Code: {response.status_code}")

posts = response.json()
print(f"\nUser has {len(posts)} posts: ")
for post in posts:
    print(f"[{post['id']}] {post['title'] [:50]}...")



# Getting all comments on post #1
response = requests.get("https://jsonplaceholder.typicode.com/posts/1/comments")

print(f"\nStatus Code: {response.status_code}")

comments = response.json()
print(f"\nThere are {len(comments)} comments under post #1: ")
for comment in comments:
    print(f"[{comment['id']}] {comment['name'] [:50]}...")


# Posting a new post (simulated) and printing the response

new_post = {
    "title": "Testing API Posting",
    "body": "Testing sending the POST request!",
    "userId": 8
}

response = requests.post("https://jsonplaceholder.typicode.com/posts", json=new_post)

print(f"\nCreated Status Code: {response.status_code}")
created_post = response.json()
print(f"Created post with id: {created_post['id']}")
print(f"Title: {created_post['title']}")