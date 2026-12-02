import requests
response= requests.get("https://jsonplaceholder.typicode.com/posts")
data = response.json()
print(type(data))
print(data[0])
print(type(data[0]))
print(data[0]["title"])
for post in data:
    if post["userId"]==1:
        print(post["title"])
import pandas as pd
df=pd.DataFrame(data)
print(df[["id","userId","title"]].head())
user1_df=df[df["userId"]==2]
print(user1_df[["id","title"]].head())
print("total posts for user 1:", len(user1_df))