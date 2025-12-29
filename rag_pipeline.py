import os
from config import GROQ_API_KEY, LLM_MODEL, TOP_K
from web_search import tavily_search
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()


llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=LLM_MODEL
)


GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError("GROQ_API_KEY is not set. Check .env loading.")

from config import LLM_MODEL

llm = ChatGroq(
    groq_api_key=GROQ_API_KEY,
    model_name=LLM_MODEL
)

def classify_query(query: str):
    query = query.lower()

    if "latest" in query or "current" in query or "recent" in query:
        return "web"
    if "compare" in query or "vs" in query:
        return "hybrid"
    return "document"

def summarize_docs(docs):
    summaries = []
    for d in docs[:3]:  # top 3 docs
        prompt = f"Summarize in 3 concise bullet points:\n{d.page_content}"
        summaries.append(llm.invoke(prompt).content)
    return summaries

def generate_answer(query, vectorstore, use_web=True, mode="Auto"):
    
    if mode == "Documents Only":
        route = "document"
    elif mode == "Web Only":
        route = "web"
    else:
        route = classify_query(query)

    context = ""
    docs = []
    doc_sources = []
    web_sources = []
    doc_summaries = []

    #sources = []

    if route in ["document", "hybrid"] and vectorstore:
        docs = vectorstore.similarity_search(query, k=TOP_K)

        for d in docs:
            context += d.page_content + "\n"

            doc_sources.append({
                "title": d.metadata.get("title", "Unknown"),
                "chunk": d.metadata.get("chunk_index", 0),
                "text": d.page_content
            })

        if docs:
            doc_summaries = summarize_docs(docs)

    if route in ["web", "hybrid"] and use_web:
        web_results = tavily_search(query)

        for w in web_results:
            context += w["content"] + "\n"

            web_sources.append({
                "title": w["title"],
                "url": w["url"],
                "snippet": w["content"]
            })

    prompt = f"""
Answer the question using the context below.
Clearly ground the answer in the sources.

Question: {query}

Context:
{context}
"""

    response = llm.invoke(prompt)
    return response.content, {
        "documents": doc_sources,
        "web": web_sources,
        "summaries": doc_summaries
    }, route

    #return response.content, sources, route
