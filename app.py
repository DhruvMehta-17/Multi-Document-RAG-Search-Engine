from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from loaders import load_uploaded_documents
from text_utils import chunk_documents
from vectorstore import index_documents, load_faiss_index
from rag_pipeline import generate_answer

st.set_page_config(page_title="Hybrid RAG Search Engine", layout="wide")

# ---------------- Sidebar ----------------
st.sidebar.title("📄 Document Manager")

use_web = st.sidebar.checkbox("Enable Tavily Web Search", value=True)

query_mode = st.sidebar.radio(
    "Query Mode",
    ["Auto", "Documents Only", "Web Only"]
)

uploaded_files = st.sidebar.file_uploader(
    "Upload documents (PDF / TXT)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if st.sidebar.button("Index Documents"):
    if not uploaded_files:
        st.sidebar.warning("Please upload documents first.")
    else:
        docs = load_uploaded_documents(uploaded_files)
        chunks = chunk_documents(docs)
        index_documents(chunks)
        st.sidebar.success("Documents Indexed Successfully")

# ---------------- Load Vectorstore ----------------
vectorstore = load_faiss_index()

# ---------------- Main UI ----------------
st.title("🔍 Hybrid RAG Search Engine")

query = st.text_input("Ask a question:")

if st.button("Search") and query:
    if not vectorstore:
        st.warning("Please index documents first.")
    else:
        answer, sources, route = generate_answer(query, vectorstore, use_web, mode=query_mode)

        icon = "📄" if route == "Document Mode" else "🌐" if route == "web Mode" else "🔀"

        tabs = st.tabs(["Answer", "📄 Document Evidence", "🌐 Web Evidence"])

        with tabs[0]:
            st.markdown(f"### {icon} Answer")
            st.write(answer)

            st.markdown("### 🧾 Top-N Document Summaries")
            for s in sources["summaries"]:
                st.write(s)

        with tabs[1]:
            if sources["documents"]:
                for s in sources["documents"]:
                    st.markdown(f"""
        **{s['title']} — Chunk {s['chunk']}**
        > {s['text'][:400]}...
        """)
            else:
                st.info("No document sources used")

        with tabs[2]:
            if sources["web"]:
                for s in sources["web"]:
                    st.markdown(f"""
        **{s['title']}**
        {s['snippet']}
        ({s['url']})
        """)
            else:
                st.info("No web results used")

