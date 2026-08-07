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
    - Roles and personas
    - System Prompts
    - Structured outputs
    - Zero and few-shot 
    - Chain of thought
    - Tree of thought
     
### Hands on:

1) Make sure you have access to the GitHub repo you will work on.
2) Set up an IDE ex: (VS Code) to be able to push and commit updates to the repo.
3) Choose a model provider (Anthropic, OpenAI, google or an open source model) that you will work with.
4) Make your first API call, to make sure your chosen model is ready and can be accessed successfully. 
5) Commit your script to the repo. 
6) Experiment with different prompts applying the different prompt techniques you learn:
    - Take one task, write five prompt variations, run each, and record what changed and why.
8) Create a CLI chatbot 
    - A configurable system prompt
    - Conversation history
    - Handling of empty/odd input
9) Create a readme file documenting the previous steps as well as the upcoming ones.

<br>

## Week 2) RAG Fundamentals

### Concepts:

(a non comprehensive list)
1) What is RAG
2) When to use it
3) Basic RAG pipeline
4) Chunking
5) Embeddings (in depth)
    - Why do we need embedding models
    - Dense vs sparse embeddings
    - How are embedding models trained
6) Semantic vs keyword search
7) Symmetric vs asymmetric search
8) Similarity metrics
9) Vector databases
10) Retrieval basics
13) Why is evaluation complicated

### Hands on:

1) Generate embeddings for short sentences, compute similarity between sentences and a query and confirm that similar sentences have higher similarity (Push the script to the repo).
2) Start implementing the blocks of the RAG pipeline:
    - Chunk the provided documents in the appropriate way. 
        - Experiment with chunck sizes and techniques to find the best initial way for your data (this way could be adjusted after evaluation in week 3).
        - Keep the metadata which will help in citation.
    - Use a vector database to embed and store the chunks.
    - Implement a function that takes a query and returns the top-k most similar chunks.
    - Build full pipeline by combining chunking, storing, retrieval and prompting.
    - Add citation/source attribution (grounding answers with the chunk it was generated from).

<br>

## Week 3) Advancements and Evaluation

### Concepts:

(a non comprehensive list)
1) RAG evaluation
   - Why is evaluation important
   - RAG failure moods
   - Retrieval evaluation metrics
   - Generation evaluation metrics
   - LLM as a judge (benefits vs limitations)
   - RAG evaluation offerings (Open RAG Eval, RAGas, DeepEval)
   - Evaluating full system
2) Retrieval tuning
    - Hybrid retrieval
    - Reranking
3) Security and Bias handling (Guardrails)
   
### Hands on:

1) Create a simple UI (streamlit/Gradio) to take documents and a question and generate the answer using the built system.
2) Create an evaluation dataset if needed to be able to evaluate the pipeline.
3) Make improvments using advanced enhancement techniques you learned.
4) Loop until the evaluation results are better and satisfying, documenting and versioning your configuartions and evaluation datasets as you iterate.
5) Create your final submission and readme (documentation) file.
5) Create a 15–20 min demo to the team - show the app, walk through the architecture, share the eval results and what you'd do next.
