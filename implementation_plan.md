# GenAI-powered E-commerce Recommendation Assistant

This project aims to build a complete Resume-ready E-commerce Recommendation Assistant using Retrieval-Augmented Generation (RAG).
We will build a simple, clean architecture with Streamlit for UI, FAISS for vector storage, HuggingFace embeddings (`all-MiniLM-L6-v2`) for semantic search, and an open-source, local-friendly LLM (`google/flan-t5-base` or `TinyLlama` based on RAM availability) via Hugging Face `transformers` to generate explainable recommendations.

## User Review Required

> [!IMPORTANT]
> - **LLM Choice**: I plan to use `google/flan-t5-base` via HuggingFace `transformers` for local inference. It runs easily on CPU without requiring an external GPU/API cost. It's great for taking context and generating explanatory summaries. We could use `TinyLlama/TinyLlama-1.1B-Chat-v1.0` if you want a more conversational feel, but it will be a larger download (~4-5GB). Is `flan-t5-base` acceptable?
> - **Dataset**: Since a dataset isn't provided, I will construct a mock `.csv` dataset covering categories like fashion (winter wear, men's trending, shoes) and electronics, with descriptions and prices in ₹ to match your query examples.

## Proposed Changes

We will build the application in a modular structure within the workspace (`c:\Users\Jatin Rajput\OneDrive\Desktop\GenAI-powered E-commerce Recommendation Assistant`).

### Core Modules

#### [NEW] `data/products.csv`
A sample e-commerce dataset containing `product_id`, `name`, `category`, `price`, and `description`.

#### [NEW] `requirements.txt`
Dependencies list: `streamlit`, `sentence-transformers`, `faiss-cpu`, `transformers`, `torch`, `pandas`.

#### [NEW] `embeddings.py`
Handles generating embeddings using `SentenceTransformer('all-MiniLM-L6-v2')`.

#### [NEW] `retriever.py`
Handles building the FAISS index (saving it in `vector_store/`), and querying it (Semantic search + metadata filtering based on the top-k matches). We will combine embedding matches with basic price constraints extracted via logic or post-filtering.

#### [NEW] `llm_pipeline.py`
Initializes a `transformers` pipeline for text generation. It takes the retrieved product details as context and the user query to formulate an answer with explainable recommendations.

#### [NEW] `app.py`
Streamlit application that ties everything together into a chat interface. It will also display the RAG pipeline flow and recommendations.

#### [NEW] `README.md`
Contains setup instructions, sample queries/outputs, and the requested educational section explaining RAG, Embeddings, Vector DB, and Semantic vs. Keyword search.

## Open Questions

- Should I include logic to strictly parse numbers (e.g., "under ₹2000") manually before vector search to hard-filter prices, or trust the vector search + LLM to primarily handle retrieving these items (which it does reasonably well but imperfectly without explicit metadata pre-filtering)? *I propose adding a small logic layer to extract "under [number]" to pre-filter the dataframe mathematically for accuracy.*
- Would you like the FAISS index to be built on startup if it doesn't exist, or be provided via an explicit `init_db.py` script? *I propose building it automatically on the first run of the app if missing.*

## Verification Plan

### Automated Tests
- N/A - we will verify primarily by running the full pipeline end-to-end.

### Manual Verification
1. I will set up the environment and run `streamlit run app.py` (simulated via local terminal commands over background processes).
2. I will send queries:
   - "Show me black shoes under ₹2000"
   - "Recommend outfits for winter"
   - "Suggest trending fashion for men"
3. Verify that the correct products are retrieved and the LLM response accurately explains *why* they were recommended.
