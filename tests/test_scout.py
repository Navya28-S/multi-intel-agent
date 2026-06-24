from tools.dataset_loader import load_posts


class ScoutAgent:

    def run(self):

        print("Scout Agent Running...")

        posts = load_posts(limit=1000)

        print(f"Collected {len(posts)} posts")

        return posts

        