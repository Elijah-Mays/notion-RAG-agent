# RAG Systems

### Big language models (LLMs) like GPT:

- Have **a lot of knowledge stored in their weights** (parameters).
- Do well on many language tasks after fine-tuning.
- BUT:
    - They **struggle to precisely retrieve specific facts**.
    - They **can’t easily update their knowledge** (you’d need to retrain them).
    - They **don’t explain where their information came from**.

---

### One solution was creating RAG Systems:

Combine:

- **Pre-trained language models (LLMs)** = “brain with general knowledge.”
- With **external memory (a database of documents, like Wikipedia) accessed during generation**.

This approach is called:

### 📌 **Retrieval-Augmented Generation (RAG)**:

- **Retrieval:** Find relevant documents when a question is asked.
- **Augmentation:** Feed these documents + the question into the LLM.
- **Generation:** The LLM uses this info to generate an answer.

## What is NLP?

**NLP = Natural Language Processing**

It is a **field of AI** focused on **making computers understand, interpret, and generate human language.**

---

### ✅ What NLP includes:

- Understanding text and speech
- Translating languages (Google Translate)
- Summarizing documents
- Sentiment analysis (detecting if text is positive/negative)
- Chatbots and virtual assistants
- Text generation (like ChatGPT)

---

### ✅ Why it matters for you:

NLP is **the core field behind language models, embeddings, RAG systems, and agentic workflows** you are building for local businesses.

**In your workflow:**

- Embedding models = NLP models that turn text into vectors
- GPT = NLP model for text generation
- Summarization, FAQ generation, chatbot logic = all NLP tasks