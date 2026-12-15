
import requests
from datetime import datetime


def fetch_data():
    url = "https://jsonplaceholder.typicode.com/posts/1"

    response = requests.get(url)
    response.raise_for_status()

    return response.json()


def save_to_file(post):
    filename = f"post_{datetime.now().strftime('%Y%m%d')}.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("AUTOMATION TOOL REPORT\n")
        file.write("======================\n")
        file.write(f"Post ID: {post.get('id')}\n")
        file.write(f"Title: {post.get('title')}\n")
        file.write(f"Body: {post.get('body')}\n")

    print(f"Results saved to {filename}")


def main():
    try:
        post = fetch_data()
        save_to_file(post)

    except requests.exceptions.RequestException as error:
        print(f"Error fetching data: {error}")


if __name__ == "__main__":
    main()
