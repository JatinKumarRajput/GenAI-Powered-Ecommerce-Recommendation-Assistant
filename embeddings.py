from sentence_transformers import SentenceTransformer

class EmbeddingModel:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        """
        Initializes the sentence transformer model for generating embeddings.
        'all-MiniLM-L6-v2' is a lightweight and efficient model perfect for semantic search.
        """
        print(f"Loading embedding model: {model_name}...")
        self.model = SentenceTransformer(model_name)
    
    def get_embedding(self, text: str):
        """
        Generates an embedding vector for a single string.
        """
        return self.model.encode(text)

    def get_embeddings(self, texts: list):
        """
        Generates embedding vectors for a list of strings.
        """
        return self.model.encode(texts)
