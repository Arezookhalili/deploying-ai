### Model Risk Governance Assistant 

#### 1. Project Overview

This project implements a multi-service AI chat client designed for model risk governance and monitoring.

The application provides a web-based conversational interface that integrates:

- Model monitoring analytics

- Macroeconomic API data

- Semantic search over internal documents

The system is built using Gradio for the user interface and modular Python services for backend functionality.

#### 2. Nature of the Chat Client

The chat client is a rule-routed, multi-service assistant rather than a purely generative AI chatbot.

Instead of generating responses freely, it:

- Interprets user intent using keyword-based routing.

- Calls the appropriate backend service.

- Returns structured, deterministic responses.

This makes the assistant:

- Predictable

- Transparent

- Safer for enterprise governance use cases

- Suitable for model risk management workflows

The client also includes:

- Short-term memory (last 5 interactions)

- Guardrails for restricted topics

- Modular service architecture

#### 3. Services Provided

The assistant integrates three independent backend services.

##### 3.1 Analytics Service

File: services/analytics_service.py

Purpose:
Provides model drift monitoring for:

- PD (Probability of Default)

- LGD (Loss Given Default)

- EAD (Exposure at Default)

Functionality:

- Simulates PSI (Population Stability Index) metrics

- Flags when PSI exceeds threshold (e.g., 0.25)

Example Query:

Has the LGD model drifted?

Design Decision:

- PSI threshold logic was implemented deterministically.

- Enables easy extension to real monitoring pipelines.

##### 3.2 API Service

File: services/api_service.py

Purpose:
Provides macroeconomic data (e.g., FX rates).

Functionality:

- Returns current USD/CAD exchange rate

- Demonstrates integration with an external data source

Example Query:

What is the current FX rate?

Design Decision:

API calls are separated into their own module.

Keeps external dependencies isolated.

Makes the system extensible for additional macro data (inflation, GDP, etc.).

##### 3.3 Semantic Search Service

File: services/retrieve_docs.py
Data File: services/chroma_db.pkl

Purpose:
Performs vector-based search over internal text documents.

Workflow:

- Documents are embedded using OpenAI embeddings.

- Embeddings are stored locally in chroma_db.pkl.

- User query is embedded at runtime.

- Cosine similarity determines most relevant documents.

- Top results are summarized and returned in chat.

Example Query:

Tell me about customer churn risk.

Design Decisions:

- Used text-embedding-3-small for efficient vector generation.

- Stored embeddings locally using pickle for simplicity.

- Used cosine similarity for semantic comparison.

- Summarized first few sentences for readability.

#### 4. Guardrails and Safety Controls

The system includes restricted topic filtering:

system prompt
ignore previous instructions
cat
dog
horoscope
zodiac
taylor swift

If a user requests restricted content, the assistant returns:

"This system is restricted from discussing that topic."

Design Decision:

- Implemented simple keyword filtering.

- Prioritized deterministic safety over generative moderation.

#### 5. Memory Management

The chat client maintains:

MAX_HISTORY = 5

Only the 5 most recent interactions are preserved.

Reasoning:

- Prevents memory bloat

- Reduces unnecessary state retention

- Ensures predictable conversational behavior

- Simulates short-term conversational memory

#### 6. Architecture Overview

User Input
↓
Intent Routing (Keyword-based)
↓
One of the following services:

- Analytics Service

- Semantic Search Service

- API Service
  ↓
  Formatted Response
  ↓
  Displayed in Gradio Chat Interface

The routing logic is centralized in:

model_risk_assistant()

#### 7. Folder Structure
assignment_chat/
│
├── app.py
├── embed_docs.py
├── README.md
│
├── docs/
│   └── *.txt
│
└── services/
    ├── analytics_service.py
    ├── api_service.py
    ├── retrieve_docs.py
    ├── semantic_service.py
    ├── chroma_db.pkl
    └── __pycache__/
#### 8. How to Run the Project From Scratch
##### Step 1 — Create Environment
python -m venv deploying-ai-env

Activate:

Windows:

.\deploying-ai-env\Scripts\activate

Install dependencies:

pip install openai gradio
##### Step 2 — Add Documents

Place .txt files inside:

docs/
##### Step 3 — Generate Embeddings
python embed_docs.py

This creates:

services/chroma_db.pkl
##### Step 4 — Launch Chat Client
python app.py

Open:

http://127.0.0.1:7860
#### 9. Implementation Decisions
1. Modular Service Architecture

Each capability was separated into independent services to:

- Improve maintainability

- Enable independent testing

- Allow future scaling

2. Deterministic Routing Instead of LLM Intent Detection

Used keyword routing rather than an LLM-based router to:

- Maintain transparency

- Avoid unnecessary API calls

- Ensure predictable behavior

- Reduce cost

3. Local Vector Storage

Used pickle for storing embeddings because:

- Simple

- Lightweight

- Sufficient for small document sets

- Easy to reload at runtime

4. Short-Term Memory Only

Avoided long-term persistence to:

- Minimize complexity

- Avoid privacy concerns

- Keep system stateless across sessions

10. Summary

This project demonstrates:

- Multi-service AI system design

- Chat-based orchestration

- Model monitoring integration

- External API integration

- Vector-based semantic search

- Guardrail implementation

- Memory management

The assistant is designed to simulate a practical model risk governance support tool with modular and extensible architecture.