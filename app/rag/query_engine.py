from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI
from app.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

# Global memory to store chat history
conversation_history = []

def rag_tariff_lookup(user_query: str):
    """
    Perform RAG-based tariff lookup with dataset context and memory.
    """

    # Load embeddings and connect to ChromaDB
    embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
    db = Chroma(persist_directory="chroma_index", embedding_function=embeddings)

    # Perform similarity search
    docs = db.similarity_search(user_query, k=3)
    context = "\n\n---\n\n".join([doc.page_content for doc in docs]) if docs else "No relevant dataset context found."

    # Build system message (instructions to the model)
    system_message = {
        "role": "system",
        "content": """
        You are a Tariff Management Assistant.
        Rules:
        1. Use dataset context first, then general knowledge.
        2. Respond only in structured bullet format.
        3. Never guess. Use 'N/A' if information is missing.
        4. Maintain conversation flow across user queries.
        5. Guide user to next logical step: tariff → sourcing → scenario simulation → material alternatives.
        """
    }

    # Prepare user message with dataset context + conversation history
    prompt = f"""
    Use the following dataset context and prior conversation to answer the user’s question.

    Dataset Context:
    {context}

    Previous Conversation:
    {conversation_history}

    User Question:
    {user_query}

    Respond in the following structured format:

    • Product: ...
    • Brand: ...
    • Country of Origin: ...
    • Material Composition: ...
    • HS Code: ...
    • HTS Code: ...
    • Tariff Rate: ...
    • Tariff Justification: ...
    • Estimated Tariff per Unit: ...
    • Total Landed Cost: ...
    • Suggested Alternative Material: ...
    • Suggested Alternative Country: ...

    End with:
    "Would you like to explore sourcing from another country, simulate scenarios, or try material alternatives?"
    """

    user_message = {
        "role": "user",
        "content": prompt
    }

    # Append user query to memory
    conversation_history.append({"role": "user", "content": user_query})

    try:
        print("📤 Sending request to OpenAI with memory...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[system_message] + conversation_history + [user_message],
            temperature=0.3,
            timeout=30
        )

        answer = response.choices[0].message.content.strip()
        print("✅ OpenAI Response:", answer)

        # Add assistant's response to memory
        conversation_history.append({"role": "assistant", "content": answer})

        return answer

    except Exception as e:
        import traceback
        traceback.print_exc()
        print("❌ OpenAI API error:", e)
        return f"Error: {e}"