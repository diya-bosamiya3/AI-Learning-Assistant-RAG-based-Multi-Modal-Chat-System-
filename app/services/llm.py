from app.services.embedding_serivce import collection
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()

llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.5
)

def query_docs(query, n_results=5):
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results["documents"][0]


def generate_answer(query):
    docs = query_docs(query)
    context = "\n".join(docs)

    prompt = f"""
    You are an AI Learning Assistant.

    Rules:
    1. If the question is general (like "hi", "what is AI"), answer normally.
    2. If context is available, use it.
    3. If user provides text, analyze it.
    4. If context is empty, DO NOT say "no context provided" — just answer normally.

    Context:
    {context}

    Question:
    {query}
    """

    response=llm.invoke(prompt)

    return response.content