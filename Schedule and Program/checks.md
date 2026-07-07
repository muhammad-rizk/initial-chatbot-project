## Week1 (Introduction)

- In one sentence, what is an LLM fundamentally trained to do?
- Where does an LLM's "knowledge" physically live, and what does that imply about updating it with new information?
- Why does a model produce confident, fluent answers that are completely wrong? (This is the diagnostic one — a good answer connects fluency to the training objective, not to a bug.)
- List the four core limitations of a base LLM and match each to a feature of the RAG assistant that addresses it.
- Is the model "thinking" when it answers? Defend your answer either way.
- What is a token, and why isn't it just a word?
- Why does counting the number of "r"s in "strawberry" trip up many models? (Diagnostic — ties the failure to tokenization, not to the model being "dumb.")
- What exactly does the context window limit — input, output, or both?
- If you have 50 PDFs but a limited context window, what does that force your retrieval step to do?
- Why might the same English sentence and its French translation cost different amounts to process?
- What's the difference between pretraining and post-training, in terms of what each one produces?
- When you have a long conversation with a model, is it learning from you? Why or why not? (Diagnostic — reveals whether they've separated training from inference.)
- Where does the "knowledge cutoff" come from?
- You need a model to answer questions about your company's internal handbook. Why is RAG usually a better first move than fine-tuning?
- Why is a raw pretrained model (before instruction tuning) awkward to use as a chatbot?

## Week2 (RAG)

- Which of the four base-LLM limitations does RAG address, and how does iFt address each?
- Does RAG change the model's weights? If not, what does it change? (Diagnostic — separates "RAG = training" from "RAG = context assembly.")
- Where does the retrieved text end up, mechanically, by the time the model sees it?
- A teammate wants the model to always answer in a strict legal tone. RAG or fine-tuning? Why? (Diagnostic — tests the knowledge-vs-behavior distinction.)
- Your entire knowledge base is one paragraph that never changes. Do you need RAG? What would you do instead?
- Context windows keep getting bigger. Why not just paste all 50 PDFs into every prompt?
- Give one case where you'd want RAG and fine-tuning together. (they are often combined)

### Embeddings

- What's the difference between a bi-encoder and a cross-encoder, and why does that difference set up the reranking step later? (Diagnostic — the strong answer connects the architecture to the speed/accuracy trade-off.)
- What are the search_document: and search_query: prefixes for, and what breaks if you forget them?
- In one sentence, how does contrastive training produce a space where meaning equals proximity?
- Is the embedding model the same model that generates the final answer? What's each one's job?

