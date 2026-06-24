import sys
import os

print("Current file:", __file__)

project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

print("Project root:", project_root)

sys.path.insert(0, project_root)

print("Python path:")
for p in sys.path[:5]:
    print(p)

from tools.embedding_tools import create_embedding

text = "ChatGPT memory stopped working"

vector = create_embedding(text)

print(type(vector))
print(len(vector))