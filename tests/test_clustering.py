import sys
import os

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, project_root)

from tools.embedding_tools import create_embedding
from sklearn.cluster import KMeans
import numpy as np

posts = [
    "ChatGPT memory stopped working",
    "Conversation history missing",
    "Memory feature broken",
    "Subscription is expensive",
    "Pricing too high"
]

embeddings = np.array([
    create_embedding(post)
    for post in posts
])

kmeans = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

labels = kmeans.fit_predict(embeddings)

for post, label in zip(posts, labels):
    print(f"Cluster {label}: {post}")