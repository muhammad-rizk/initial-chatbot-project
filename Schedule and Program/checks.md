## Week1 (Introduction)

### Nature of LLMs

1) What is an LLM fundamentally trained to do?
    - Neural network based on transformer archritecture.
    - Trained to do one simple thing (objective): given a sequence of text, predict the next token.
    - The knowledge is compressed into billions of numerical weights, learned from a massive text corpus.
2) Where does an LLM's "knowledge" physically live, and what does that imply about updating it with new information?
    - it lives in its weights which means that to change it we need to retrain the model not just chat with it.
3) 
    a) Why does a model produce confident, fluent answers that are completely wrong? (This is the diagnostic one — a good answer connects fluency to the training objective, not to a bug.) <br>
    b) Is the model "thinking" when it answers? Defend your answer either way.
    - The model doesn't think or reason it is just a pattern completer that generated statistically likely continuation to a sentence and truth is not a part of its objective.
4) List the four core limitations of a base LLM and match each to a feature of the RAG assistant that addresses it.
    - Hallucinations
    - Knowledge cutoff
    - No access to private documents
    - No built-in notion of a source or citation

### Tokenization and Context

1)  What is a token, and why isn't it just a word?
    - subword pieces produced by a byte-pair-encoding scheme.
    - Tokenization matters in (cost, context window and chunking)
2) Why does counting the number of "r"s in "strawberry" trip up many models? (Diagnostic — ties the failure to tokenization, not to the model being "dumb.")
    - Models never see letters, only tokens.
3) What exactly does the context window limit — input, output, or both?
    - The maximum number of tokens (input and output combined) the model can attend to at once.
    - The context limit is what forces us to retrieve only the top-k chunks rather than stuffing in every document to the LLM.
4) Why might the same English sentence and its French translation cost different amounts to process?
    - code and non-English text are often less token-efficient depending on the tokenizer and LLM APIs charge us per token.

### Training 
1) What's the difference between pretraining and post-training, in terms of what each one produces?
    - Pre-training: 
        - Self-supervised next-token prediction over an enormous text corpus.
        - where essentially all of the model's raw capability, world knowledge and the knowledge cutoff comes from (after training, the weights are frozen).
        - The expensive phase.
    - Post-training:
        - Supervised fine-tuning (instruction tuning) teaches the model to act like a helpful assistant that follows instructions rather than just continuing text.
        - Shapes behavior.
        - Preference-based methods like RLHF or DPO align it with human preferences around helpfulness, honesty, and tone.
2) When you have a long conversation with a model, is it learning from you? Why or why not? (Diagnostic — reveals whether they've separated training from inference.)
    - No it is not learning because after training the weights are frozen and just having a conversation will not update those weights.
    - A reason why RAG exists.
3) Where does the "knowledge cutoff" come from?
    - The training phase.
4) You need a model to answer questions about your company's internal handbook. Why is RAG usually a better first move than fine-tuning or retaining?
    - Rather than retraining the model to teach it our documents (slow, expensive, and overkill), we inject the relevant knowledge into the context at inference time.

### Inference
1) Walk me through what happens, step by step, from your prompt to a complete generated answer.
    - It's autoregressive: the model takes the current sequence, computes a probability distribution over what the next token should be, picks one, appends it to the sequence, and repeats, feeding its own output back in as new input, until it emits a stop token or hits a length limit.
    - Each step produces raw scores (logits) over the entire vocabulary, which a softmax turns into a probability distribution; the sampling strategy then decides which token is actually chosen.
2) The model has already generated half a sentence that's heading somewhere wrong. Can it "go back" and fix the earlier tokens? Why or why not? (Diagnostic — tests whether they grasp autoregression.)
    - The model doesn't write a whole answer at once, or "plans" the response and then types it out. It commits token by token, conditioning only on everything generated so far.
3) Why does generating a long answer take longer than a short one, beyond just "more text"?
    - Generation is one token at a time and sequential. (the input prompt is processed in a parallel "prefill" pass, then output tokens are generated sequentially in the "decode" phase — this explains why a long prompt is cheaper per-token than a long generation.)
4) Inference is stateless. What does your CLI chatbot have to do every single turn as a result?
    - manually build conversation history.

### Temperature and Sampling 
1) What is sampling? 
2) What does temperature actually do to the model's output, mechanically?
    - Inference hands us a probability distribution over the next token. Sampling is how we pick from it.
    - Greedy decoding: always takes the single highest-probability token (fully deterministic).
    - Temperature: scales the logits before the softmax:
        - Below 1 sharpens the distribution (the model concentrates on its top choices, more predictable).
        - Above 1 flattens it (more diverse, more "creative," but more prone to incoherence).
        - Temperature 0 collapses to greedy (temperature 0 is near-deterministic but not always perfectly so, because things like floating-point and batching on the backend can introduce small variation.)
    - top-k: restricts sampling to the k most probable tokens.
    - top-p (nucleus) sampling: restricts to the smallest set of tokens whose cumulative probability crosses p (which is adaptive, staying narrow when the model is confident and widening when it's unsure).
3) Would you want high or low temperature for the document assistant's answers, and why?
    - Low as we want faithful, grounded answers, not creative embellishment.
4) Does raising the temperature make the model more knowledgeable or more correct? Explain.
    - it only reshapes a probability distribution. It changes how the model chooses among what it already considers likely; it doesn't add knowledge or reasoning.

### API Structures
1) What are the three message roles, and what is each one for?
    - system (the instructions, persona, and behavioral frame)
    - user (the human's input)
    - assistant (the model's prior replies)
2) The API is stateless. So how does a chatbot "remember" what you said three turns ago? 
    - "Conversation memory" is an illusion you construct by keeping the running list of messages and re-sending the whole thing each turn.
3) What's the difference between a system prompt and a user message?
4) What two pieces of metadata come back with a response, and what would you use each for?
    - The response comes back with the generated text plus metadata you'll actually use: token usage broken into prompt vs. completion tokens (this is your cost accounting), and a stop/finish reason telling you why generation ended - natural stop, hit max_tokens, etc.
5) Why does the same {role, content} structure matter when we might switch from Ollama to a hosted provider later?

### Embeddings
1) What is an embedding, and what does "distance" between two embeddings represent?
    - An embedding is a vector that represents a piece of text as a point in a high-dimensional space.
    - Semantic similarity becomes geometric proximity: texts with similar meaning land near each other, and unrelated texts land far apart.
2) How is semantic search different from keyword search, and when does that difference matter? (Diagnostic - the vocabulary-gap insight should surface here.)
    - Keyword search: searches by keywords.
    - Semantic search: it matches meaning rather than exact words, which is what lets a question phrased differently from the document still find the right passage.
3) The top retrieved chunk has the highest similarity score but doesn't actually contain the answer. How is that possible? (This one separates real understanding from "similarity = right.")
    - similarity is not truth and not even guaranteed relevance.

### Zero and Few shot prompting Techniques 
1) Zero vs Few-shot 
    - Zero-shot means you ask for the task with no examples.
    - Few-shot means you include a handful of worked examples in the prompt before the real input.
    - The model is a pattern completer, and few-shot examples establish the pattern it should continue.
2) What kind of task benefit most from few-shot — and what specifically do examples pin down that prose instructions struggle with?
    - Reach for zero-shot first because it's cheaper and simpler, and add few-shot when the task is ambiguous, needs a specific format, or the model keeps drifting from what you want.
3) Do few-shot examples make the model better on future, separate calls? Why or why not? (Diagnostic - ties back to statelessness and frozen weights.)
    - The examples live entirely in that one prompt's context, and because the API is stateless, the next call knows nothing about them unless you include them again.

### Personas and Roles
1) What does assigning a persona actually change about the output and what does it not change? (Diagnostic - the strong answer says "style/framing, not knowledge or accuracy.")
    - It works because the role acts as a conditioning frame that biases the model toward the vocabulary, tone, depth, and assumptions statistically associated with that persona in its training data.
    - It does not add knowledge or reliability; it mostly shapes style and framing.
2) 
    a) Why might "you are an expert doctor" be risky rather than helpful in a system that must be trustworthy? <br>
    b) Does a confident persona make a hallucinated answer better or worse? Why?
        - A persona can make a wrong answer sound more authoritative, which is actively dangerous in a grounded-QA project — a confident expert tone on a hallucinated answer is worse than a hesitant one.

### Structured Outputs
1) Why do you need structured output at all - what's the problem with free-form prose when the output feeds more code?
    - The model's output is often an input to more code, and code needs structure it can parse reliably.
2) What should your code do defensively after receiving a supposedly-structured response?
    - We should validate the output and handle failures.
3) How do structured outputs and few-shot examples reinforce each other?
    - Few shot gives examples of the structured output wanted

### Chain of Thought
1) Why does generating reasoning before the answer help, in terms of how autoregressive generation works?
    - When it commits to an answer immediately, it has no room to work - but when it generates reasoning first, that reasoning becomes part of the context the final answer is conditioned on. It's effectively giving the model space to "work out loud," and for multi-step problems.
2) Is the model's stated reasoning a reliable explanation of how it actually got the answer? Why is this a trap?
    - the stated reasoning is not guaranteed to be the model's actual reasoning. It can produce plausible-looking steps that rationalize an answer it would have given anyway so a chain of thought is not a reliable explanation even when it improves the result.
3) What does CoT cost, and when is it not worth using?
    - CoT costs tokens and latency (you're generating more text) so it's not free and not always worth it for simple lookups.
4) For which kind of RAG question would CoT actually help, versus being overkill?
    - For a straightforward question, CoT is often overkill. But for multi-hop questions, or that require a small inference across sources, having the model reason over the retrieved context before answering can improve faithfulness. 
5) How do "reasoning models" relate to hand-written chain-of-thought prompting?
    - Newer "reasoning models" bake CoT in and do extended internal thinking automatically, but the underlying principle is the same.

### System Prompts
1) What's the difference between the system prompt and a user message — in terms of both role and what belongs in each? (Diagnostic — job-description vs. individual-task framing.)
    - System prompt:
        - Top-level instruction that frames the entire interaction - the persistent behavioral context that sits above the turn-by-turn user/assistant exchange.
2) The CLI chatbot's system prompt seems to persist across turns even though the API is stateless. How is that actually working under the hood?
    - The system prompt only shapes behavior because we include it in the messages array on every call; it's not stored server-side.
3) What kinds of instruction belong in the system prompt rather than being repeated every turn?
    - Its job is to set the rules, persona, constraints, and format that should hold for every turn, as distinct from the user messages that carry the specific request.
4) Is the system prompt guaranteed to be obeyed? What later technique exists precisely because it isn't?
    - A system prompt is a strong bias, not a hard guarantee. A determined user prompt or an injected instruction from a retrieved document can sometimes override it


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

