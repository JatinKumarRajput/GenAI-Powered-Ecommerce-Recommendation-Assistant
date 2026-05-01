import streamlit as st
from retriever import ProductRetriever
from llm_pipeline import LLMPipeline

# Page Config
st.set_page_config(page_title="GenAI E-commerce Assistant", page_icon="🛍️", layout="wide")

st.title("🛍️ GenAI-powered E-commerce Assistant")
st.markdown("""
Welcome to the smart shopping assistant! Ask for product recommendations in natural language.
For example: *'Show me black shoes under ₹2000'*, *'Suggest trending fashion for men'*, or *'Recommend winter wear'*.
""")

# Load Models (cached to prevent reloading on every UI interaction)
@st.cache_resource
def load_models():
    with st.spinner("Loading Vector Database & Embeddings..."):
        retriever = ProductRetriever()
    with st.spinner("Loading LLM (flan-t5-base)... this may take a moment."):
        llm = LLMPipeline()
    return retriever, llm

try:
    retriever, llm = load_models()
except Exception as e:
    st.error(f"Error loading models: {e}")
    st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("Ask me for product recommendations..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)

    # Process assistant response
    with st.chat_message("assistant"):
        with st.spinner("Searching for relevant products..."):
            # 1. Retrieve Context from Vector Store
            retrieved_products = retriever.query(prompt, top_k=3)
        
        if not retrieved_products:
            st.warning("No relevant products found.")
        else:
            with st.spinner("Generating explanation..."):
                # 2. Get LLM Explanation
                llm_explanation = llm.generate_response(prompt, retrieved_products)
                
            # Display LLM explanation
            st.markdown(f"**🤖 Assistant:** {llm_explanation}")
            
            # Display the products in a styled layout
            st.markdown("### Suggested Products:")
            cols = st.columns(len(retrieved_products))
            for i, prod in enumerate(retrieved_products):
                with cols[i]:
                    st.write(f"**{prod['name']}**")
                    st.write(f"**Price:** ₹{prod['price']}")
                    st.write(f"**Category:** {prod['category']}")
                    st.caption(prod['description'])
            
            # Form complete response for chat history
            st.session_state.messages.append({"role": "assistant", "content": llm_explanation})
