import os
import pickle
from openai import OpenAI
from pathlib import Path
from numpy import dot
from numpy.linalg import norm

# Load documents with embeddings
CHROMA_DB_FILE = Path(__file__).parent / "chroma_db.pkl"
with open(CHROMA_DB_FILE, "rb") as f:
    documents = pickle.load(f)

print(f"Loaded {len(documents)} documents from {CHROMA_DB_FILE}")

# Setup API Gateway client (needed only if you want to re-embed or do LLM queries)
client = OpenAI(
    base_url="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
    api_key="any-value",
    default_headers={"x-api-key": os.getenv("API_GATEWAY_KEY")}
)

# Function to compute cosine similarity
def cosine_similarity(vec1, vec2):
    return dot(vec1, vec2) / (norm(vec1) * norm(vec2))

# Simple semantic search
def semantic_search(query, top_k=1):
    # Get embedding for the query
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=query
    )
    query_embedding = response.data[0].embedding

    # Compute similarity with each document
    similarities = []
    for doc in documents:
        sim = cosine_similarity(query_embedding, doc["embedding"])
        similarities.append((sim, doc))

    # Sort by similarity descending
    similarities.sort(reverse=True, key=lambda x: x[0])

    # Return top_k documents
    return [doc for sim, doc in similarities[:top_k]]

# --- Example usage ---
if __name__ == "__main__":
    while True:
        query = input("Enter your query (or 'exit' to quit): ")
        if query.lower() == "exit":
            break

        results = semantic_search(query)
        print("\nMost relevant document(s):")
        for doc in results:
            print(f"\n📄 {doc['name']}\n{doc['text'][:500]}...")  # show first 500 chars
        print("\n" + "-"*50 + "\n")