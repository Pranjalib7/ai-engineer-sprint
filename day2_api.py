import requests
import pandas as pd

# 1. Fetch live public data (top 5 recent posts from JSONPlaceholder)
url = "https://jsonplaceholder.typicode.com/posts"
response = requests.get(url, timeout=10)

# Check that the request succeeded (200 means OK)
response.raise_for_status()

# Convert JSON response into a Python list of dictionaries
posts = response.json()

# 2. Put into a Pandas DataFrame (a table) and view the first 5 rows
df = pd.DataFrame(posts)
print("Total posts fetched:", len(df))
print("\nFirst 5 titles:")
print(df[["id", "title"]].head(3))
print(df.loc[0, "body"])