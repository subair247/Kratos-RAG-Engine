# Kratos GenAI RAG Assistant Engine

An enterprise-grade, context-grounded Retrieval-Augmented Generation (RAG) conversational engine. The platform couples an asynchronous Python FastAPI backend server with a responsive frontend chat layout to serve localized documentation insights securely with built-in hybrid semantic fallbacks.

---

🚀 **Live Production Dashboard:** [https://kratos-rag-engine.onrender.com/]

## 1. System Architecture Diagram

+------------------------------------------------------------------------+
|                          Web Browser Client                            |
|                 (Frontend UI HTML/CSS Dashboard Panel)                 |
+------------------------------------------------------------------------+
|                                                 ^                      |
| [POST] /api/chat                                | [JSON Payload]       |
v                                                 |                      |
+------------------------------------------------------------------------+
|                         FastAPI Router Layer                           |
|                       (app/routes/chat.py)                             |
+------------------------------------------------------------------------+
|                                                                        |
+---+---> [STEP 1 & 2] Check Local Memory & Cache Hydration Status       |
|                                                                        |
v                                                                        |
+------------------------------------------------------------------------+
|                     Text Similarity Search Engine                      |
+------------------------------------------------------------------------+
|                                                                        |
|---> [PRIMARY] Google Text-Embedding-004 API Query                      |
|        |                                                               |
|        +---> [FAIL/EMPTY STATE]                                        |
|                    v                                                   |
|              [HYBRID FALLBACK]                                         |
|              Execute Local Term Frequency Keyword Engine               |
|              Iterating over 'docs.json' Data Matrix                    |
|                                                                        |
v                                                                        |
+------------------------------------------------------------------------+
|                    Grounding & Policy Evaluation Gate                  |
|                 (Similarity Score Cut-Off: Score >= 0.01)              |
+------------------------------------------------------------------------+
|                                                                        |
|---> [PASS] Compile Context & Hydrate System Prompt                     |
|---> [FAIL] Reject Session to Prevent Hallucinations                    |
|                                                                        |
v                                                                        |
+------------------------------------------------------------------------+
|                        Inference LLM Layer                             |
|               (Google Gemini 1.5 Flash API Endpoint)                   |
+------------------------------------------------------------------------+


---

## 2. Core Operational Workflows

### Semantic RAG Pipeline Sequence
1. **Request Intake:** The frontend UI transmits a session chat payload containing a string message and a session tracker token directly to the API endpoint.
2. **Knowledge Extraction:** The backend reads text documents straight from the local disk matrix memory cache.
3. **Similarity Engine Selection:** The architecture executes a primary vector space query. If a network anomaly occurs or 0 semantic matches return, it dynamically passes operations to the local search fallback module.
4. **Context Insulation:** Verified data chunks are structured into isolated parameters, injected into a secure system prompt template, and delivered to the inference core.

---

## 3. Engineering Strategies

### Embedding & Fallback Strategy
* **Primary Semantic Vector Model:** Leverages the high-dimensional `text-embedding-004` embedding layer to map contextual textual data points.
* **Secondary Keyword Fallback:** Employs a robust text match processor utilizing regex-based alphanumeric token boundaries and set-intersection logic to score content similarity directly when network channels drop.

### Similarity Search Scoring Logic
The local fallback engine evaluates the relevance score between user queries and stored documentation strings using token intersection metrics:

$$\text{Score} = \frac{|Q_{\text{tokens}} \cap D_{\text{tokens}}|}{|Q_{\text{tokens}}|}$$

Where:
* $Q_{\text{tokens}}$ represents the distinct set of alphanumeric words found within the processed query string.
* $D_{\text{tokens}}$ represents the distinct set of processed terms localized within the text document context block.

---

## 4. Prompt Engineering Reasoning

To maximize system security and enforce predictable output control during inference operations, the engine encapsulates raw user input strings using a **Context-Insulated System Wrapper Template**:
* **Constraint Isolation:** System prompts explicitly mandate that the core generation module use *only* the structural documentation context blocks injected into the payload.
* **Anti-Hallucination Boundaries:** If contextual similarity parameters fall below a strict validation threshold ($0.01$), the pipeline intercepts the payload and drops processing before hitting the LLM model layer, saving token footprint cost and blocking hallucinated behavior.

---

## 5. Local Setup Instructions

### Prerequisites
* Python Installed (`C:\Python314\python.exe` or equivalent global environment environment)
* A valid Gemini API Key string fetched via Google AI Studio

### Installation Steps

1. Clone the repository workspace layout onto your local machine filesystem:
   ```powershell
   git clone [https://github.com/subair247/Kratos-RAG-Engine.git]
   cd Kratos-RAG-Engine
Establish dependencies and load external module requirements:

PowerShell
pip install -r requirements.txt
Initialize the production backend server using your specific Python runtime path wrapper environment:

C:\Python314\python.exe run_server.py

Launch the user dashboard:
Open your target web browser utility tool and navigate immediately to the live connection address layout:

[http://127.0.0.1:8000](http://127.0.0.1:8000)


6. Execution Profiles & Application Deliverables
The application workspace environment delivers the following fully optimized features:

Asynchronous Endpoint Controls: Blazing fast message request speeds using lightweight FastAPI route schemas.

Resilient Architecture Core: Network failure prevention that guarantees proper system output during connectivity drops.

Intuitive Dark UI Panel: Beautiful responsive dashboard setup complete with full session reset tracking thread variables.