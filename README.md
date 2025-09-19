# 📄 RAG PDF Q&A System

A **Retrieval-Augmented Generation (RAG)** system built **from scratch** using **Streamlit**.  
Upload a PDF and interact with it by asking natural language questions. The system retrieves the most relevant document chunks using semantic search and generates contextual answers with OpenAI models.  

🔗 **Live Demo**: [Try it on Streamlit Cloud](https://8ae8rs9yhtn3ejxrvbylnr.streamlit.app/)

---

## 🚀 Features
- Built **from scratch** without pre-built RAG frameworks (no LangChain, no LlamaIndex)  
- PDF text extraction with **PyMuPDF (`fitz`)**  
- Semantic chunking for large documents  
- Embedding generation with **SentenceTransformers (`all-MiniLM-L6-v2`)**  
- Semantic similarity search with **cosine similarity**  
- Answer generation powered by **OpenAI GPT models**  
- Clean and interactive **Streamlit UI**  
- Deployed seamlessly on **Streamlit Cloud**  

---

## 🛠️ Tech Stack
- **Python**  
- **Streamlit**  
- **PyMuPDF (`fitz`)**  
- **SentenceTransformers**  
- **scikit-learn**  
- **OpenAI API**  

---

---

## 🔑 Configuration

The app requires an **OpenAI API Key**:  
- You’ll be prompted to enter it in the app when running locally or via the hosted version.  
- You can get one from [OpenAI](https://platform.openai.com/).  

---

## 🌐 Deployment

This project was **coded entirely from scratch** and deployed on **Streamlit Community Cloud**.  

👉 Live App: [https://8ae8rs9yhtn3ejxrvbylnr.streamlit.app/](https://8ae8rs9yhtn3ejxrvbylnr.streamlit.app/)

---

## 📌 Future Improvements

- 📂 Support for multiple file uploads  
- 🧩 Smarter chunking with overlap awareness  
- 🔄 Option to use different embedding models  
- 🗄️ Integration with vector databases (FAISS, Pinecone, Weaviate)  

---

## 🤝 Contributions

Contributions, issues, and feature requests are welcome!  
Feel free to **fork the repo** and open a **pull request (PR)**.  

---

