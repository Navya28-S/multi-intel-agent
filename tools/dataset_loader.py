import pandas as pd

from models.post import Post


def load_posts(limit=1000):

    df = pd.read_csv("dataset/reddit_data.csv")

    df = df.fillna("")

    posts = []

    for _, row in df.head(limit).iterrows():

        post = Post(
            title=row["title"],
            text=row["text"],
            subreddit=row["subreddit"]
        )

        posts.append(post)

    return posts