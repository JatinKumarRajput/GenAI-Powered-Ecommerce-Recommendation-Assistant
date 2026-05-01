# 🛍️ GenAI-powered E-commerce Recommendation Assistant

A complete, resume-ready **Retrieval-Augmented Generation (RAG)** pipeline designed to act as an intelligent e-commerce shopping assistant. The system allows users to ask for products in natural language, searches through a mock vector database for relevant items using semantic matching, and generates explainable recommendations using an open-source Large Language Model (LLM).

---

## 🚀 Features

- **Semantic Search**: Understands the *intent* of your query rather than relying on exact keyword matching.
- **Conversational UI**: Clean, interactive Streamlit frontend.
- **Fully Local & Free**: Uses HuggingFace `sentence-transformers` for embeddings and `google/flan-t5-base` for text generation. No paid APIs required!
- **Fast Vector Storage**: Employs FAISS (Facebook AI Similarity Search) to index and retrieve products in milliseconds.
- **Explainable Recommendations**: The LLM doesn't just show products; it explains *why* they fit your criteria based on their features and price.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.9+
- Pip package manager

### 2. Installation
Clone the repository, navigate into the directory, and install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Running the App
Start the Streamlit application. The first run will automatically build the FAISS index and download the open-source embedding and LLM models.

```bash
streamlit run app.py
```

*Note: The initial download for the models (`all-MiniLM-L6-v2` and `flan-t5-base`) might take a few minutes depending on your internet connection.*

---

## 🧪 Sample Queries to Try

Once the app is running, try asking:
1. *"Show me black shoes under ₹2000"*
2. *"Recommend outfits for winter"*
3. *"Suggest trending fashion for men"*
4. *"I need some good headphones for travel"*

### Sample Output Expectations:
**Query:** *"Show me black shoes under ₹2000"*
**Assistant Context Retrieval:** Retrieves `Classic Black Running Shoes (₹1500)`.
**LLM Explanation:** *"I recommend the Classic Black Running Shoes. They match your preference for black shoes and are priced at ₹1500, which is well under your budget of ₹2000."*

---

## 🧠 Educational Section: How It Works under the Hood

This project demonstrates a production-grade NLP architecture called **RAG**.

### 1. What is RAG (Retrieval-Augmented Generation)?
RAG is a technique that combines a retriever system (like a search engine) with an LLM. Instead of asking an LLM to answer from its general (and potentially outdated) memory, RAG first searches a private dataset for relevant information, then gives that data to the LLM to formulate a precise, factual answer.
**Why it matters:** It eliminates LLM hallucinations and allows AI to generate answers based on your proprietary e-commerce data.

### 2. How Embeddings Work
Text data (like a product description) must be converted into a format a computer understands: numbers. An **embedding model** (we use `SentenceTransformer`) converts text into a high-dimensional vector (a long list of numbers). Similar sentences map to similar coordinates in this vector space. 

### 3. Why a Vector DB is Used (FAISS)
When a user asks a question, we convert their question into a vector too. To find matching products, we need to find the vectors closest to the query vector. Doing this sequentially for millions of products is too slow. **FAISS** is a specialized database designed to efficiently store and mathematically calculate the "nearest neighbors" of high-dimensional vectors in milliseconds.

### 4. Keyword Search vs. Semantic Search
- **Keyword Search:** Looks for exact word matches. If you search *"warm clothes"*, but the database says *"winter jacket"*, it won't find a match because the words are different.
- **Semantic Search (What we use):** Understands the *meaning*. Because *"warm clothes"* and *"winter jacket"* have similar underlying meanings, their embeddings are close together in the vector space, allowing the system to successfully retrieve the jacket!

---

## 📂 Project Structure

- `app.py`: The Streamlit web interface and chat orchestrator.
- `embeddings.py`: Handles vector conversions using SentenceTransformers.
- `retriever.py`: Manages the FAISS indexing and vector similarity search.
- `llm_pipeline.py`: Loads the FLAN-T5 model and constructs the prompt generation logic.
- `data/products.csv`: A mock dataset of products across categories.
- `vector_store/`: Directory where the pre-computed FAISS index is saved.

---

### Author
Designed as a modern Resume-ready AI Portfolio Project.
