import os
import requests
import streamlit as st
from dotenv import load_dotenv

from embeddings import model
from vector_DB import retrieve_chunks
from context_builder import build_context


# ============================================================
# Configuration
# ============================================================

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/responses"

headers = {
    "Authorization": f"Bearer {api_key}",
    "Content-Type": "application/json"
}


# ============================================================
# System Prompt
# ============================================================

system_prompt = """
You are a helpful document assistant.

Use only the provided context to answer the user's question.
Do not use outside knowledge.

If the answer cannot be found in the provided context, say exactly:

"I couldn't find the answer in the provided documents."

When answering, cite the source filename and page number
for information taken from the provided context.

Use this citation format:

(Source: filename, Page: number)

Example:

The bank note was issued in England.

(Source: the-1000000-bank-note.pdf, Page: 3)

Only cite source filenames and page numbers that actually
appear in the provided context.

Do not invent or guess citations.
"""


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="Document Assistant",
    page_icon="📚",
    layout="centered"
)


# ============================================================
# UI Header
# ============================================================

st.title("📚 Document Assistant")
st.write("Ask questions about your documents using RAG.")


# ============================================================
# Sidebar
# ============================================================

with st.sidebar:
    st.header("⚙️ Settings")

    top_k = st.slider(
        "Number of retrieved chunks",
        min_value=1,
        max_value=5,
        value=3
    )

    st.divider()

    st.write("**Model:**")
    st.write("openai/gpt-oss-20b")

    st.write("**Embedding:**")
    st.write("all-MiniLM-L6-v2")

    st.write("**Vector DB:**")
    st.write("ChromaDB")


# ============================================================
# Chat History
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


# ============================================================
# Display Previous Messages
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ============================================================
# User Input
# ============================================================

user_input = st.chat_input("Ask a question about your documents...")


if user_input:

    # --------------------------------------------------------
    # Display user message
    # --------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)


    # --------------------------------------------------------
    # Retrieve relevant chunks
    # --------------------------------------------------------

    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):

            try:

                results = retrieve_chunks(
                    user_input,
                    model,
                    top_k=top_k
                )

                context = build_context(results)

            except Exception as e:

                st.error(
                    f"Retrieval failed:\n\n{e}"
                )

                st.stop()


        # ----------------------------------------------------
        # Prepare prompt
        # ----------------------------------------------------

        current_prompt = f"""
Context:

{context}

Question:

{user_input}
"""


        # ----------------------------------------------------
        # Call Groq
        # ----------------------------------------------------

        data = {
            "model": "openai/gpt-oss-20b",
            "input": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": current_prompt
                }
            ]
        }


        with st.spinner("Generating answer..."):

            try:

                response = requests.post(
                    url,
                    headers=headers,
                    json=data,
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()

            except requests.exceptions.RequestException as e:

                st.error(
                    f"Groq API request failed:\n\n{e}"
                )

                st.stop()


        # ----------------------------------------------------
        # Extract response text
        # ----------------------------------------------------

        try:

            ai_response = None

            for item in result["output"]:

                if "content" in item:

                    for content in item["content"]:

                        if content.get("type") == "output_text":

                            ai_response = content["text"]

                            break

                if ai_response is not None:
                    break


            if ai_response is None:

                st.error(
                    "Could not find output text in the Groq response."
                )

                st.stop()


        except (KeyError, TypeError):

            st.error(
                "Unexpected response format from Groq."
            )

            st.stop()


        # ----------------------------------------------------
        # Display answer
        # ----------------------------------------------------

        st.markdown(ai_response)


        # ----------------------------------------------------
        # Sources
        # ----------------------------------------------------

        with st.expander("📖 Retrieved Sources"):

            documents = results["documents"][0]
            metadatas = results["metadatas"][0]

            for i, (document, metadata) in enumerate(
                zip(documents, metadatas),
                start=1
            ):

                st.markdown(
                    f"### Source {i}"
                )

                st.write(
                    f"**File:** {metadata['source']}"
                )

                st.write(
                    f"**Page:** {metadata['page']}"
                )

                st.write(document)

                if i < len(documents):
                    st.divider()


        # ----------------------------------------------------
        # Save assistant message
        # ----------------------------------------------------

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": ai_response
            }
        )