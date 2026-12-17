
import requests
from collections import Counter

API_URL = "https://jsonplaceholder.typicode.com/posts"

def fetch_posts():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        posts = response.json()
        print("API Data Retrieved Successfully!")
        return posts

    except requests.exceptions.RequestException as error:
        print("API Error:", error)
        return []

def count_user_posts(posts):
    return dict(Counter(
        post["userId"] for post in posts
    ))

def filter_user_posts(posts, user_id):
    return [
        post for post in posts
        if post["userId"] == user_id
    ]
