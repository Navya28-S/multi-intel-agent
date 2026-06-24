import sys
import os

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, project_root)

from tools.embedding_tools import create_embedding
from numpy import dot
from numpy.linalg import norm


def cosine_similarity(a, b):
    return dot(a, b) / (norm(a) * norm(b))


text1 = "ChatGPT memory stopped working"
text2 = "Conversation history missing"
text3 = "Subscription is expensive"


emb1 = create_embedding(text1)
emb2 = create_embedding(text2)
emb3 = create_embedding(text3)

print(
    "Memory vs History:",
    cosine_similarity(emb1, emb2)
)

print(
    "Memory vs Pricing:",
    cosine_similarity(emb1, emb3)
)