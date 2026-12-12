
import requests
from datetime import datetime


def fetch_data():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1"
    )

    if response.status_code == 200:
        return response.json()

    return {}


def save_to_file(post):
    filename = f"post_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w") as file:
        file.write(f"Title: {post.get('title', 'No title found')}\n")
        file.write(f"Body: {post.get('body', 'No body found')}\n")

    print(f"Results saved to {filename}")


if __name__ == "__main__":
    post = fetch_data()

    if post:
        save_to_file(post)
    else:
        print("Failed to fetch data.")
