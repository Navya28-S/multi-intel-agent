from models.reddit_post import RedditPost


def get_mock_posts():

    posts = [

        RedditPost(
            id="1",
            title="ChatGPT memory stopped working",
            body="Saved preferences disappear after updates",
            score=150,
            subreddit="ChatGPT"
        ),

        RedditPost(
            id="2",
            title="Conversation history missing",
            body="History is not syncing across devices",
            score=120,
            subreddit="OpenAI"
        ),

        RedditPost(
            id="3",
            title="Memory feature broken",
            body="ChatGPT forgets user settings",
            score=95,
            subreddit="ChatGPT"
        ),

        RedditPost(
            id="4",
            title="ChatGPT pricing too expensive",
            body="Monthly subscription cost is high",
            score=80,
            subreddit="technology"
        )

    ]

    return posts