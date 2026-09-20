# Before running:
# Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
# .venv\Scripts\Activate


import os
import requests

from dotenv import load_dotenv

from deepeval import evaluate
from deepeval.evaluate import AsyncConfig, CacheConfig
from deepeval.models import OllamaModel

from deepeval.metrics import (
    FaithfulnessMetric,
    AnswerRelevancyMetric
)

from deepeval.test_case import LLMTestCase

from embeddings import model
from vector_DB import retrieve_chunks
from context_builder import build_context


# ============================================================
# 1. Load environment variables
# ============================================================

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY was not found in the .env file."
    )


# ============================================================
# 2. Groq API configuration
# ============================================================

url = "https://api.groq.com/openai/v1/responses"

headers = {
    "Authorization": f"Bearer {groq_api_key}",
    "Content-Type": "application/json"
}


# ============================================================
# 3. System prompt
# ============================================================

system_prompt = """

You are a helpful assistant.

Use only the provided context to answer the user's question.
Do not use outside knowledge.

If the answer cannot be found in the context, say:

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
# 4. Questions used for evaluation
# ============================================================

evaluation_questions = [
    "Why could the narrator not deposit the million-pound bill at the Bank of England?",
    
    "What did the narrator have to do with the million-pound bill while waiting for the men to return?",
    
    "What kind of suit did the tailor initially select for the narrator?",
    
    # "What happened when Tod and the proprietor realized that the narrator had a million-pound bill?",
    
    # "Where was the narrator staying after he became able to buy whatever he wanted?"
]


# ============================================================
# 5. Create the local Judge model
# ============================================================

judge_model = OllamaModel(
    model="qwen2.5:7b",
    base_url="http://localhost:11434",
    temperature=0
)


# ============================================================
# 6. Create DeepEval metrics
# ============================================================

faithfulness_metric = FaithfulnessMetric(
    threshold=0.5,
    model=judge_model,
    include_reason=True,
    async_mode=False
)


answer_relevancy_metric = AnswerRelevancyMetric(
    threshold=0.5,
    model=judge_model,
    include_reason=True,
    async_mode=False
)


# ============================================================
# 7. Function that runs ONE question through our RAG
# ============================================================

def run_rag(question):

    # --------------------------------------------------------
    # Retrieve the top 3 chunks from Chroma
    # --------------------------------------------------------

    results = retrieve_chunks(
        question,
        model,
        top_k=3
    )


    # --------------------------------------------------------
    # Get the actual retrieved documents
    # --------------------------------------------------------

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]


    # --------------------------------------------------------
    # Build the context exactly like main.py
    # --------------------------------------------------------

    context = build_context(results)

    print("\n" + "=" * 60)
    print(f"Question: {question}")
    print("=" * 60)
    print("RETRIEVED CONTEXT:")
    print(context)
    print("=" * 60)


    # --------------------------------------------------------
    # Create the prompt sent to Groq
    # --------------------------------------------------------

    current_prompt = f"""

Context:

{context}

Question:

{question}

"""


    # --------------------------------------------------------
    # Send request to Groq
    # --------------------------------------------------------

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

        raise RuntimeError(
            f"Groq API request failed: {e}"
        )


    # --------------------------------------------------------
    # Extract Groq's answer
    # --------------------------------------------------------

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
            print("\nUnexpected Groq response:")
            print(result)
            raise RuntimeError("Could not find output text in Groq response.")

    except (KeyError, TypeError):
        print("\nUnexpected Groq response:")
        print(result)
        raise RuntimeError("Unexpected response format from Groq API.")


    # --------------------------------------------------------
    # Create retrieval_context for DeepEval
    # --------------------------------------------------------

    retrieval_context = []

    for document, metadata in zip(documents, metadatas):

        retrieval_context.append(
            (
                f"Source: {metadata['source']}\n"
                f"Page: {metadata['page']}\n"
                f"{document}"
            )
        )


    # --------------------------------------------------------
    # Return everything needed for evaluation
    # --------------------------------------------------------

    return ai_response, retrieval_context


# ============================================================
# 8. Generate DeepEval test cases
# ============================================================

test_cases = []


for question in evaluation_questions:

    print("\n" + "=" * 60)

    print(f"Question: {question}")

    print("=" * 60)


    actual_output, retrieval_context = run_rag(question)


    print("\nGenerated answer:")

    print(actual_output)


    test_case = LLMTestCase(

        input=question,

        actual_output=actual_output,

        retrieval_context=retrieval_context

    )


    test_cases.append(test_case)


# ============================================================
# 9. Run DeepEval
# ============================================================

print("\n")
print("=" * 60)
print("Starting DeepEval evaluation...")
print("=" * 60)


results = evaluate(

    test_cases=test_cases,

    metrics=[
        faithfulness_metric,
        answer_relevancy_metric
    ],

    async_config=AsyncConfig(
        run_async=False
    ),

    cache_config=CacheConfig(
        use_cache=False,
        write_cache=False
    )

)


print("\n")
print("=" * 60)
print("Evaluation finished.")
print("=" * 60)