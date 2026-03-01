from services.analytics_service import check_model_drift
from services.api_service import get_fx_rate
from services.retrieve_docs import semantic_search

# Test analytics service
print("=== Analytics Service Test ===")
for model in ["PD", "LGD", "EAD"]:
    result = check_model_drift(model)
    print(f"{model} drift check: {result}")

# Test API service
print("\n=== API Service Test ===")
fx_rate = get_fx_rate()
print(f"FX rate: {fx_rate}")

# Test semantic search
print("\n=== Semantic Search Test ===")
query = "customer churn risk"
results = semantic_search(query)
if results:
    for r in results:
        print(f"📄 {r['name']}\nPreview: {r['text'][:200]}...\n")
else:
    print("No documents found for query:", query)