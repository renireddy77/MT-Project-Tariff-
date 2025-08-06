# app/rag/query_engine.py
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def rag_tariff_lookup(user_query: str):
    # Load embeddings + Chroma index
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    db = Chroma(persist_directory="chroma_index", embedding_function=embeddings)

    # Search dataset
    docs = db.similarity_search(user_query, k=3)

    if docs and len(docs) > 0:
        context = "\n\n---\n\n".join([doc.page_content for doc in docs])
        print(f"Retrieved {len(docs)} documents for query: {user_query}")
    else:
        context = "No relevant tariff data found. Use general tariff knowledge."
        print(f"No documents found for query: {user_query}")

    # Prompt template
    prompt = f"""
    You are a tariff management assistant. Use the context below to answer the question.

    Context:
    {context}

    Question: {user_query}

    Respond ONLY in the following structured format (always fill all fields, if unknown write 'N/A'):

    - Product: ...
    - Brand: ...
    - Country of Origin: ...
    - Material Composition: ...
    - HS Code: ...
    - HTS Code: ...
    - Tariff Rate: ...
    - Tariff Justification: ...
    - Estimated Tariff per Unit: ...
    - Total Landed Cost: ...
    - Suggested Alternative Material: ...
    - Suggested Alternative Country: ...
    """

    try:
        response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": prompt}],
)
        answer = response.choices[0].message.content.strip()
        print(f"Answer: {answer}")
        return answer
    except Exception as e:
        print("OpenAI API error:", e)
        return f"Error: {e}"