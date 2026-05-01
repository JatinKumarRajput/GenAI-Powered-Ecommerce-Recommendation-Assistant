from transformers import pipeline

class LLMPipeline:
    def __init__(self, model_name="google/flan-t5-base"):
        print(f"Loading LLM model: {model_name}...")
        self.generator = pipeline("text2text-generation", model=model_name)

    def generate_response(self, query: str, retrieved_context: list):
        if not retrieved_context:
            return "Sorry, I couldn't find products matching your request. Try changing your query."

        # Format context
        context_str = ""
        for i, item in enumerate(retrieved_context):
            context_str += (
                f"{i+1}. {item['name']} (₹{item['price']}) - {item['description']}\n"
            )

        # STRONGER PROMPT (key improvement)
        prompt = f"""
User wants: {query}

Products:
{context_str}

Recommend the best products in a friendly way.
Mention product names and why they match.

Answer:
"""

        try:
            result = self.generator(
                prompt,
                max_length=200,
                do_sample=True,
                temperature=0.7,
                top_p=0.9
            )

            response = result[0]['generated_text']

            #  Clean unwanted artifacts
            response = response.strip()
            return response

        except Exception as e:
            print("LLM Error:", e)
            return "I found some good products, but couldn't generate a proper explanation."

# Test
if __name__ == "__main__":
    llm = LLMPipeline()
    dummy_context = [
        {
            "name": "Running Shoes Grey/Neon",
            "category": "Shoes",
            "price": 2100,
            "description": "High-performance sports shoes."
        }
    ]
    print(llm.generate_response("I need cool running shoes", dummy_context))