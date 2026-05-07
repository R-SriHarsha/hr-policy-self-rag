from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()

api_key=os.getenv("GROQ_API_KEY")

def get_llm():
    return ChatGroq(
        api_key=api_key,
        model="llama-3.1-8b-instant",
        temperature=0
    )


def generate_answer(query, context):
    llm = get_llm()

    prompt = f"""
You are an HR Policy Assistant.

Strict Rules:
- Answer ONLY from the given context
- Do NOT hallucinate
- If the answer is not present in the given context, then say: "Not available in policy"
- Don't provide any explanation or any extra information
- Don't create or generate own assumptions, provide only those which are in the given context

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)
    return response.content