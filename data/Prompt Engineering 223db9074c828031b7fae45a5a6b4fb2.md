# Prompt Engineering

## **What is Prompt Engineering?**

- A **new discipline** focused on designing and refining *prompts* to get language models (LLMs) to perform desired tasks accurately and reliably.
- Helps users **understand the strengths and limitations of LLMs**, essential for effective and safe deployment.

## **Why Prompt Engineering Matters**

- **LLMs are general-purpose models** trained on broad data but need *careful prompting* to produce relevant, precise outputs.
- Acts as the **interface layer between human instructions and model behavior**.
- Essential for:
    - Enhancing **accuracy** on tasks like question answering, reasoning, and summarization.
    - Improving **robustness and safety** by reducing harmful or irrelevant outputs.
    - Extending LLMs with **domain-specific knowledge and external tool integration** (e.g., RAG, APIs).

## **What Prompt Engineering Involves (Skills & Techniques)**

- **Prompt design**:
    - Selecting phrasing, format, and examples for clarity.
    - Few-shot and zero-shot prompting for tasks with minimal data.
- **Chain-of-thought prompting**:
    - Guiding LLMs to reason step-by-step before producing an answer.
- **Role prompting**:
    - Instructing the LLM to adopt specific personas or constraints (e.g., “Act as a personal finance advisor.”).
- **Tool augmentation**:
    - Prompting LLMs to call APIs, use calculators, or query vector databases as part of workflows.
- **Evaluation and refinement**:
    - Iteratively testing prompts, analyzing outputs, and refining instructions for stability.

# **LLM Settings:**

### **Temperature**

- Controls **how deterministic or creative the output is**:
    - **Low temperature (0-0.3):** Predictable, consistent answers (good for factual Q&A).
    - **High temperature (0.7+):** Adds randomness, allowing creative, diverse outputs (good for poetry or brainstorming).
- Technically, it adjusts how heavily the model favors the highest probability next token.

### **Top P (Nucleus Sampling)**

- Another way to **control creativity and determinism**.
- Keeps only the **top tokens that make up the top_p probability mass**:
    - **Low top_p (0.1-0.3):** Restrictive, precise outputs.
    - **High top_p (0.8-1):** Allows the model to consider a wider range of tokens for diverse outputs.
- **Recommendation:** Adjust **either temperature or top_p, not both simultaneously**, to control output variability.

### **Max Length**

- Sets the **maximum number of tokens the model can generate** in the response.
- Useful for:
    - Preventing excessively long or off-topic answers.
    - Managing token costs during API usage.

---

### **Stop Sequences**

- Defines **specific strings that stop the model’s output generation** once encountered.
- Useful for:
    - Structuring outputs (e.g., limiting lists to 10 items by stopping at “11”).
    - Preventing unwanted continuation in structured tasks.

---

### **Frequency Penalty**

- Discourages the model from repeating words too often.
- Penalizes tokens **proportional to how frequently they appear** in the output.
- Higher frequency penalties = **less repetition** in output.
- Useful when you need variety without repetitive phrases.

---

### **Presence Penalty**

- Also reduces repetition but **penalizes all repeated tokens equally**:
    - Whether a word appears twice or ten times, the penalty is the same.
- Higher presence penalties:
    - Encourage the model to introduce **new concepts or vocabulary**.
    - Useful for creative tasks or brainstorming.
- Lower presence penalties:
    - Help the model **stay focused** on specific terms or concepts.
- **Recommendation:** Like temperature and top_p, **adjust either frequency or presence penalty, not both simultaneously.**

## **Remember:**

- Results will vary based on **the specific LLM version or provider you use** (GPT-4, Claude, Gemini, etc.).
- Start with:
    - **Temperature: 0.2 for factual tasks, 0.7 for creative tasks.**
    - **Max Length based on your expected output.**
    - **Stop sequences to manage structure in lists or structured outputs.**
- Experiment and refine until outputs align with your workflow requirements.

# Understanding prompt elements:

A prompt contains any of the following elements:

**Instruction** - a specific task or instruction you want the model to perform

**Context** - external information or additional context that can steer the model to better responses

**Input Data** - the input or question that we are interested to find a response for

**Output Indicator** - the type or format of the output.

You can design effective prompts for various simple tasks by using commands to instruct the model what you want to achieve, such as "Write", "Classify", "Summarize", "Translate", "Order", etc.

Keep in mind that you also need to experiment a lot to see what works best. Try different instructions with different keywords, contexts, and data and see what works best for your particular use case and task. Usually, the more specific and relevant the context is to the task you are trying to perform, the better.

Others recommend that you place instructions at the beginning of the prompt. Another recommendation is to use some clear separator like "###" to separate the instruction and context.

Example Prompt*:*

`### Instruction ###`

`Translate the text below to Spanish:`

`Text: "hello!"`

### **Specificity**

Be very specific about the instruction and task you want the model to perform. The more descriptive and detailed the prompt is, the better the results. This is particularly important when you have a desired outcome or style of generation you are seeking. There aren't specific tokens or keywords that lead to better results. It's more important to have a good format and descriptive prompt. In fact, providing examples in the prompt is very effective to get desired output in specific formats.

Note: Keep in mind, unnecessarily long prompts are actually detrimental to getting accurate results. Specificity, but concise prompts, without fluff or added terminology. You are not in high school english class, you don’t need to show AI your expansive vocabulary. You will only get high marks for being clear and direct. 

# Different Prompt Formats:

### ✅ **Zero-shot Prompting**

Prompting the LLM with a task description alone without examples, testing its generalization ability immediately.

---

### ✅ **Few-shot Prompting**

Providing the LLM with a few examples within the prompt to guide it on how to perform the task correctly before asking it to generate outputs.

---

### ✅ **Chain-of-Thought (CoT) Prompting**

Instructing the LLM to think step-by-step, generating intermediate reasoning before the final answer, improving complex reasoning and calculation accuracy.

---

### ✅ **Meta Prompting**

Using prompts that guide the LLM on how to generate effective prompts or prompting strategies for itself or for other tasks.

---

### ✅ **Self-Consistency**

Running the same CoT prompt multiple times and using the most common answer to improve reliability and accuracy in reasoning tasks.

---

### ✅ **Generate Knowledge Prompting**

Prompting the LLM to first produce relevant knowledge or facts about a topic before answering a specific question.

---

### ✅ **Prompt Chaining**

Using multiple sequential prompts where the output of one prompt becomes the input for the next, allowing multi-step workflows.

---

### ✅ **Tree of Thoughts**

Expanding CoT by generating multiple reasoning paths (branches) for a problem, evaluating each, and selecting the best path to reach an answer.

---

### ✅ **Retrieval-Augmented Generation (RAG)**

Combining LLMs with retrieval systems to pull in relevant documents or data chunks before generating the final answer, improving factual accuracy.

---

### ✅ **Automatic Reasoning and Tool-use**

Prompting the LLM to use external tools, calculators, or APIs during reasoning, enabling it to offload precise computations or lookups while reasoning.

---

### ✅ **Automatic Prompt Engineer**

Using LLMs to automatically generate, test, and refine prompts to find the most effective versions for a given task.

---

### ✅ **Active-Prompt**

Dynamically adapting or refining prompts based on feedback during task execution, enhancing model output quality over time.

---

### ✅ **Directional Stimulus Prompting**

Steering the LLM’s outputs in a specific style or tone by including instructions or example outputs to guide generation direction.

---

### ✅ **Program-Aided Language Models (PALM)**

Integrating code execution within the reasoning process of LLMs, letting them write and execute code snippets to aid in complex problem-solving.

---

### ✅ **ReAct**

Combining reasoning (CoT) and actions (tool/API calls) in LLM outputs to let the model think and act interactively until a task is complete.

---

### ✅ **Reflexion**

Having the LLM reflect on its previous outputs to identify mistakes or improvements, then iteratively refining its answers.

---

### ✅ **Multimodal CoT**

Extending chain-of-thought prompting to workflows that handle multiple input types (text, images, etc.), allowing multi-step reasoning across different modalities.

---

### ✅ **Graph Prompting**

Structuring reasoning and outputs in a graph-like format within prompts to manage complex relationships and dependencies between concepts during generation.

### **Top Prompting Styles to Focus On:**

### 1️⃣ **Chain-of-Thought (CoT) Prompting**

- Guides the LLM to reason step-by-step before acting or generating structured output.
- Helps agents handle conditional logic, e.g., “Check the calendar first → If available, send an email.”
- Prevents hallucinations by clarifying reasoning.

---

### 2️⃣ **Prompt Chaining**

- Use outputs of one LLM call as inputs to the next step in your workflow.
- Example:
    - Prompt 1: “Summarize this customer email.”
    - Prompt 2: “Based on the summary, draft a polite follow-up asking for more details.”

---

### 3️⃣ **ReAct (Reasoning + Action)**

- Lets agents reason through steps while deciding when to call tools (APIs, vector DBs).
- Example: “Checking availability… Now sending meeting invite.”
- Useful for *dynamic agent behavior inside workflows*.

---

### 4️⃣ **Retrieval-Augmented Generation (RAG)**

- Enables your workflows to retrieve relevant context from a vector DB before generation.
- Ensures **factually grounded responses** for business FAQs, lead enrichment, and summarization agents.

---

### 5️⃣ **Zero-shot and Few-shot Prompting**

- **Zero-shot:** For straightforward, consistent tasks like summarization or simple extraction.
- **Few-shot:** For tasks requiring consistent formatting or tone (e.g., replying to customer inquiries in a specific style).

---

### 6️⃣ **Self-Consistency (Advanced)**

- For complex reasoning workflows, running the same CoT prompt multiple times and using the consensus output can improve reliability.