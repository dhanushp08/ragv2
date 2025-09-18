import streamlit as st
import fitz
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from openai import OpenAI

st.title("📄 RAG PDF Q&A System")
st.markdown("Upload a PDF and ask questions based on its content.")

openai_api_key = st.text_input("Enter OpenAI API Key", type="password")

pdf_file = st.file_uploader("Upload PDF", type="pdf")

@st.cache_resource
def process_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = "".join([page.get_text() for page in doc])
    text = ' '.join(text.replace('\n',' ').split())
    chunks = []
    start = 0
    chunk_size = 1000
    overlap = 100
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

@st.cache_resource
def compute_embeddings(chunks):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode(chunks, show_progress_bar=False)
    return embeddings

if pdf_file:
    chunks = process_pdf(pdf_file)
    embeddings = compute_embeddings(chunks)
    st.success(f"PDF processed into {len(chunks)} chunks.")

    query = st.text_input("Ask a question about this PDF:")
    if st.button("Get Answer") and query:
        query_embedding = SentenceTransformer('all-MiniLM-L6-v2').encode([query])
        similarities = cosine_similarity(query_embedding, embeddings)
        top_k_idx = similarities[0].argsort()[-5:][::-1]
        retrieved_chunks = [chunks[i] for i in top_k_idx]

        context = "\n\n".join(retrieved_chunks)
        prompt = f"""Answer the following question based on the provided context.
If the answer cannot be found in the context, say you don't know.

Question: {query}

Context: {context}
"""

        client = OpenAI(api_key=openai_api_key)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )
        st.write(response.choices[0].message.content)
