# Week 4 Mini Project - API se data laakar file me save karna
# Yeh API + automation dono ka mix hai:
# 1) JSONPlaceholder API se posts laata hai
# 2) Unke titles ek text file me save kar deta hai (automation)

import requests


def posts_lao(limit=10):
    try:
        response = requests.get(
            "https://jsonplaceholder.typicode.com/posts", timeout=10
        )
        posts = response.json()
    except requests.exceptions.RequestException:
        print("Internet nahi hai, posts nahi mile.")
        return []
    return posts[:limit]


def file_me_save_karo(posts, file_naam="posts.txt"):
    with open(file_naam, "w", encoding="utf-8") as f:
        for post in posts:
            f.write(f"{post['id']}. {post['title']}\n")
    print(len(posts), "posts", file_naam, "me save ho gaye.")


if __name__ == "__main__":
    posts = posts_lao(10)
    for post in posts:
        print(post["id"], "-", post["title"])
    if posts:
        file_me_save_karo(posts)
