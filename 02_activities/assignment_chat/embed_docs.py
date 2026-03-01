import os
from openai import OpenAI
from pathlib import Path
import pickle

print("KEY:", os.getenv("API_GATEWAY_KEY"))

# Setup API Gateway client
client = OpenAI(
    base_url="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
    api_key="any-value",
    default_headers={
        "x-api-key": os.getenv("API_GATEWAY_KEY")
    }
)

# Folder with documents
DOCS_FOLDER = Path(__file__).parent / "docs"
CHROMA_DB_FILE = Path(__file__).parent / "chroma_db.pkl"

# Read text files
documents = []
for file in DOCS_FOLDER.glob("*.txt"):
    text = file.read_text(encoding="utf-8")
    documents.append({"name": file.name, "text": text})

# Generate embeddings
for doc in documents:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=doc["text"]
    )
    doc["embedding"] = response.data[0].embedding
    print(f"Embedded {doc['name']} → vector length {len(doc['embedding'])}")

for doc in documents:
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=doc["text"]   # <-- use actual document text
    )
    doc["embedding"] = response.data[0].embedding  # <-- store embedding

# Save embeddings locally
with open(CHROMA_DB_FILE, "wb") as f:
    pickle.dump(documents, f)

print(f"✅ Embedded {len(documents)} documents and saved to {CHROMA_DB_FILE}")