import ollama


MODEL = "llama3.2:3b"

# Start small because you have 8 GB RAM
MAX_DOCUMENT_CHARS = 5000


def ask_ai(document_text, question):

    # Limit document size
    document_text = document_text[:MAX_DOCUMENT_CHARS]

    prompt = f"""
You are a professional document analysis assistant.

Answer the user's question using ONLY the
information provided in the document.

Rules:
Always start with greetings.
1. Do not invent information.
2. If the answer is not available, say:
   "The information is not available in the document."
3. Keep the answer concise.
4. Use bullet points when useful.
5. Clearly distinguish facts from assumptions.

DOCUMENT:
--------------------
{document_text}
--------------------

USER QUESTION:
{question}

ANSWER:
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]


def summarize_document(document_text):

    document_text = document_text[:MAX_DOCUMENT_CHARS]

    prompt = f"""
You are a professional document analyst.

Summarize the document below.

Provide:
Always start with greetings.
1. Executive Summary
2. Key Points
3. Important Requirements
4. Important Risks or Issues
5. Key Actions / Next Steps

Do not invent information.

DOCUMENT:
--------------------
{document_text}
--------------------
"""

    response = ollama.chat(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]