import pandas as pd
import requests
try:
    posts_resp = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=10)
    users_resp = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
    posts_resp.raise_for_status()
    users_resp.raise_for_status()
    posts_df = pd.DataFrame(posts_resp.json())
    users_df = pd.DataFrame(users_resp.json())
except requests.RequestException as err:
    print(f"Network error while fetching feeds: {err}")
    raise SystemExit(1)
print(f"Posts: {len(posts_df)} | Users: {len(users_df)}")

choice = input("\nChoose a feed (1 = Posts, 2 = Users): ").strip()

if choice == "1":
    print("\n--- Top 3 Post Titles ---")
    for idx, title in enumerate(posts_df["title"].head(3), start=1):
        print(f"{idx}. {title}")
elif choice == "2":
    print("\n--- Users ---")
    for _, row in users_df.iterrows():
        print(f"- {row['name']} (@{row['username']})")
else:
    print("Invalid choice. Please enter 1 or 2.")