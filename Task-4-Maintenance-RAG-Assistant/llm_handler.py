
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_answer(query, retrieved_chunks):

    # Check whether relevant documents were retrieved
    if not retrieved_chunks:
        return "The maintenance knowledge base does not contain sufficient information to answer this question."

    # Combine retrieved chunks into context
    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):

        context += f"""
        Source: {chunk['source']}
        Content: {chunk['content']}
        """

    # Create grounded prompt
    prompt = f"""
    You are an industrial maintenance assistant.

    Answer the user's question using ONLY the information
    provided in the retrieved context below.

    Rules:
    1. Do not use external knowledge.
    2. Do not invent maintenance instructions.
    3. If the answer is not supported by the context,
       clearly state that sufficient information is unavailable.
    4. Provide a clear and understandable answer.

    Retrieved Context:
    {context}

    User Question:
    {query}

    Answer:
    """

    try:

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            return "Unable to generate an answer."

        return response.text.strip()

    except Exception as e:

        print("Gemini answer generation error:", e)

        return "Unable to generate an answer due to a temporary AI service issue."
