from tools.embedding_tools import create_embedding
from tools.theme_generator import generate_theme
from tools.sentiment_analyzer import analyze_sentiment
from tools.theme_mapper import map_theme

from sklearn.cluster import KMeans


class AnalystAgent:

    def run(self, posts):

        print("\nAnalyst Agent V5 Running...")

        # Create text corpus
        texts = []

        for post in posts:
            text = post.title + " " + post.text
            texts.append(text)

        # Generate embeddings
        embeddings = []

        for text in texts:
            embedding = create_embedding(text)
            embeddings.append(embedding)

        # Cluster posts
        kmeans = KMeans(
            n_clusters=10,
            random_state=42
        )

        labels = kmeans.fit_predict(embeddings)

        # Group posts by cluster
        clusters = {}

        for label, post in zip(labels, posts):

            if label not in clusters:
                clusters[label] = []

            clusters[label].append(post)

        print(f"Found {len(clusters)} clusters")

        analyzed_clusters = []

        # Analyze each cluster
        for label, cluster_posts in clusters.items():

            # Generate raw theme
            raw_theme = generate_theme(cluster_posts)

            # Convert raw theme to human-readable theme
            theme = map_theme(raw_theme)

            # Sentiment analysis
            sentiment = analyze_sentiment(cluster_posts)

            cluster_data = {
                "theme": theme,
                "posts": cluster_posts,
                "sentiment": sentiment
            }

            analyzed_clusters.append(cluster_data)

        return analyzed_clusters