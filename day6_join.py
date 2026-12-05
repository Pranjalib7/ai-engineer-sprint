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
merged_df = posts_df.merge(
    users_df[["id","name","username"]],
    left_on = "userId",
    right_on = "id",
    how="left",
)
print(merged_df[["name","title"]].head(5))