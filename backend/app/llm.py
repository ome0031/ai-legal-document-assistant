import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables from the project root
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")


def get_llm():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    llm = ChatGroq(model="openai/gpt-oss-120b", temperature=0)

    return llm


def generate_answer(question, context):

    llm = get_llm()

    prompt = ChatPromptTemplate.from_template("""
You are an AI assistant that analyzes legal documents.

Answer the user's question using ONLY the provided document context.

Instructions:
1. Do not invent facts or legal clauses.
2. If information is missing or blank, clearly mention that.
3. If the answer is not available in the context, say:
   "The answer was not found in the provided document context."
4. Explain your answer clearly and concisely.
5. Mention relevant clauses or section numbers when available.

Document context:
{context}

User question:
{question}

Answer:
""")

    chain = prompt | llm

    response = chain.invoke({"question": question, "context": context})

    return response.content
