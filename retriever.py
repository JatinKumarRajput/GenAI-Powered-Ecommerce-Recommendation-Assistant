import os
import faiss
import pandas as pd
import numpy as np
from embeddings import EmbeddingModel

class ProductRetriever:
    def __init__(self, data_path="data/products.csv", index_path="vector_store/faiss_index.bin"):
        self.data_path = data_path
        self.index_path = index_path
        self.embedder = EmbeddingModel()
        self.df = None
        self.index = None
        self._initialize_retriever()

    def _load_data(self):
        print("Loading CSV from:", self.data_path)

        # Load CSV safely
        self.df = pd.read_csv(
            self.data_path,
            engine="python",
            on_bad_lines="skip"
        )

        # Clean column names
        self.df.columns = self.df.columns.str.strip().str.lower()
        print("Columns:", self.df.columns.tolist())

        # Validate required columns
        expected_cols = ['product_id', 'name', 'category', 'price', 'description']
        if not all(col in self.df.columns for col in expected_cols):
            raise ValueError(f"❌ CSV format incorrect. Found columns: {self.df.columns}")

        # Drop null rows
        self.df = self.df.dropna()

        # Convert price to numeric (important)
        self.df['price'] = pd.to_numeric(self.df['price'], errors='coerce')
        self.df = self.df.dropna(subset=['price'])

        # Create search text (✅ FIXED POSITION)
        self.df['search_text'] = self.df.apply(
            lambda x: f"Name: {x['name']} | Category: {x['category']} | Price: ₹{x['price']} | Description: {x['description']}",
            axis=1
        )

        print("Data loaded successfully. Rows:", len(self.df))

    def _initialize_retriever(self):
        self._load_data()

        # Build or load FAISS index
        if os.path.exists(self.index_path):
            print("📦 Loading existing FAISS index...")
            self.index = faiss.read_index(self.index_path)
        else:
            print("⚡ Building FAISS index for the first time...")
            self._build_index()

    def _build_index(self):
        texts = self.df['search_text'].tolist()
        embeddings = self.embedder.get_embeddings(texts)

        embeddings = np.array(embeddings).astype('float32')
        dimension = embeddings.shape[1]

        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings)

        os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
        faiss.write_index(self.index, self.index_path)

        print(f" FAISS index built and saved at {self.index_path}")

    def query(self, user_query: str, top_k: int = 3):
        from query_parser import parse_query

        # 1. Parse query
        parsed = parse_query(user_query)

        # 2. APPLY FILTER HERE (THIS BLOCK)
        filtered_df = self.df.copy()

        if parsed["max_price"]:
            filtered_df = filtered_df[filtered_df["price"] <= parsed["max_price"]]

        if parsed["category"]:
            filtered_df = filtered_df[
                filtered_df["category"].str.lower() == parsed["category"]
            ]

        for word in parsed["keywords"]:
            filtered_df = filtered_df[
                filtered_df["name"].str.lower().str.contains(word) |
                filtered_df["description"].str.lower().str.contains(word)
            ]

        # fallback
        if len(filtered_df) == 0:
            filtered_df = self.df.copy()

        # 3. NOW DO FAISS SEARCH (AFTER FILTER)
        texts = filtered_df['search_text'].tolist()
        embeddings = self.embedder.get_embeddings(texts)
        embeddings = np.array(embeddings).astype('float32')

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)

        query_embedding = self.embedder.get_embedding(user_query)
        query_embedding = np.array([query_embedding]).astype('float32')

        distances, indices = index.search(query_embedding, top_k)

        # 4. Collect results
        results = []
        for idx in indices[0]:
            row = filtered_df.iloc[idx]
            results.append({
                "product_id": row["product_id"],
                "name": row["name"],
                "category": row["category"],
                "price": row["price"],
                "description": row["description"]
            })

        # 5. Sort (optional but recommended)
        def score(product, query):
            score = 0

            q = query.lower()

            # keyword boost
            if "black" in q and "black" in product["name"].lower():
                score += 2

            if "shoe" in q and "shoe" in product["category"].lower():
                score += 2

            # price preference (cheaper = better)
            score += (5000 - product["price"]) / 1000

            return score


        results = sorted(results, key=lambda x: score(x, user_query), reverse=True)

        return results


#  Local testing
if __name__ == "__main__":
    retriever = ProductRetriever()
    res = retriever.query("black running shoes under 2000", top_k=2)
    print("Test Results:", res)