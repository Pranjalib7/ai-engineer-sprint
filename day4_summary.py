import pandas as pd
import requests
response=requests.get("https://jsonplaceholder.typicode.com/posts")
data=response.json()
df=pd.DataFrame(data)
print(df.columns)
print(df["title"].head())
print(df["userId"].value_counts())
print(f"loaded{len(df)} posts across {df['userId'].nunique()}users.")
user1_df = df[df["userId"] ==1]
print(user1_df["title"])
pd.set_option("display.max_colwidth",None)
print(user1_df["title"])
est_df = df[df["title"].str.contains("est", case=False, na=False)]
print(f"Found {len(est_df)} titles containing 'est'.")
print("\n--- Feed Summary ---")
print(f"Total posts: {len(df)} | Unique users: {df['userId'].nunique()}")
print(f"Matches for 'est': {len(est_df)}")
if len(est_df) > 0:
    print(f"First 'est' headline: {est_df['title'].iloc[0]}")
def search_headlines(dataframe, keyword):
    matches = dataframe[dataframe["title"].str.contains(keyword, case=False, na=False)]
    print(f"\nKeyword '{keyword}' -> {len(matches)} match(es)")
    for title in matches["title"].head(3):
        print(f"  - {title}")

search_headlines(df, "qui")
user_keyword = input("\nEnter a keyword to search headlines (or press Enter for 'qui'): ").strip()
keyword_to_use = user_keyword if user_keyword else "qui"
search_headlines(df, keyword_to_use)
print("\n--- Latest 5 Headlines ---")
for idx, title in enumerate(df["title"].head(5), start=1):
    print(f"{idx}. {title}")
    