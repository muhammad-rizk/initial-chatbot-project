# 3-4 Weeks AI Internship Program 

## Week 1) Foundations 

### Concepts:

(a non comprehensive list)
1) **Foundations of LLMs** 
    - Nature of LLMs
    - Tokenization and Context
    - How are they trained 
    - How does inference work
    - Temperature and sampling 
    - LLMs APIs Structure
    - Embeddings
2) **Prompt Engineering Techniques**
    - Zero and few-shot 
    - Roles and personas
    - Structured outputs
    - Chain of thought
    - System Prompts 

### Hands on:

1) Make sure you have access to the GitHub repo you will work on.
2) Set up an IDE ex: (VS Code) to be able to push and commit updates to the repo.
3) Choose a model provider (Anthropic, OpenAI, google or an open source model) that you will work with.
4) Make your first API call, to make sure your chosen model is ready and can be accessed successfully. 
5) Commit your script to the repo. 
6) Experiment with different prompts applying the different prompt techniques you learn: take one task, write five prompt variations, run each, and record what changed and why.
7) Create a CLI chatbot 
    - A configurable system prompt
    - Conversation history
    - Handling of empty/odd input
8) Create a readme  file

<br>

## Week 2) RAG Fundamentals

### Concepts:

(a non comprehensive list)
1) What is RAG
2) When to use it
3) Embeddings (in depth)
    - Symmetric vs asymmetric embeddings
4) Semantic Vs keyword search
5) Similarity 
6) Chunking
7) Vector databases
8) Retrieval basics
9) RAG pipeline
10) Why is evaluation complicated

### Hands on:

1) Generate embeddings for short sentences, compute similarity between sentences and a query and confirm that similar sentences have higher similarity. (Push the ranking script to the repo)
2) (Optional) - use a symmetric embedding model to embed a certain chosen content then use an asymmetric one and compare how similarity to a query changes.
3) Start implementing the blocks of the RAG pipeline:
    - Chunk provided documents in the appropriate way. 
    (Experiment with chunck sizes and techniques to find the best way for your data.)
    - Use a vector database to embed and store the chunks.
    - Implement a function that takes a query and returns the top-k most similar chunks.
    - Build full pipeline by combining chunking, storing, retrieval and prompting.
    - Add citation/source attribution (grounding answers with the chunk it was generated from).

<br>

## Week 3) Advancements and Evaluation

### Concepts:

(a non comprehensive list)
1) Gaurdrails
2) RAG evaluation
3) Retrieval tuning 
4) Reranking 
    - Why do we use it ?
    - bi-encoder vs cross-encoder

### Hands on:

1) create a simple UI (streamlit) to take documents and a question and generate the answer.
2) create an evaluation dataset if needed to be able to judge the pipeline.
3) Make improvments using advanced enhancement techniques you learned
4) Loop until the evaluation results are better and satisfying. 
5) Create your final submission and readme file.
5) Create a 15–20 min demo to the team — show the app, walk through the architecture, share the eval results and what you'd do next.