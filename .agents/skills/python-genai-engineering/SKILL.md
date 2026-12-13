---
name: python-genai-engineering
description: >-
  Enterprise GenAI Engineering in Python: OpenAI SDK, LLM fundamentals & model selection,
  structured outputs, RAG (chunking, embeddings, vector retrieval, citations), Agentic AI
  (tool calling, ReAct loops, state & guardrails), and Evaluation (RAG triad, golden datasets,
  LLM-as-a-Judge).
---

# GenAI Engineering: OpenAI, LLMs, RAG, Agentic AI & Evaluation

> **Project Integration**: Powers the AI Copilot layer of the **Enterprise Inventory & Knowledge Copilot** — enabling natural-language inventory/order queries via Agentic tool calling, policy/catalog Q&A via RAG, and automated quality gates via LLM-as-a-Judge.

---

## 1. Core Concepts & Enterprise Patterns

### A. LLMs, Models & OpenAI SDK Foundations
- **Tokenization & Context Windows**: LLMs process subword tokens (~4 chars/token in English), not characters. Input + output tokens must fit within the model's context window and drive latency and cost.
- **Sampling Parameters**:
  - `temperature` (0.0–2.0): Controls randomness. Use `0.0` (or low values) for deterministic extraction, classification, SQL/tool calling, and LLM-as-a-Judge; higher values for brainstorming.
  - `top_p`: Nucleus sampling; typically tune either `temperature` or `top_p`, not both.
- **Model Selection Tradeoffs**:
  - **Flagship / Reasoning models** (e.g., `gpt-4o`, `o3` / reasoning series): Complex multi-step planning, difficult tool orchestration, subtle judge rubrics.
  - **Mini / Fast models** (e.g., `gpt-4o-mini`): High-throughput classification, entity extraction, simple RAG synthesis, routing.
  - **Embedding models** (e.g., `text-embedding-3-small`, `text-embedding-3-large`): Dense vector representations for semantic search.
- **OpenAI Python SDK Patterns**:
  - Use `AsyncOpenAI` inside FastAPI async endpoints to avoid blocking the event loop.
  - **Structured Outputs**: Bind responses to Pydantic v2 `BaseModel` schemas (`client.beta.chat.completions.parse(..., response_format=MySchema)` or JSON Schema) instead of brittle regex parsing.
  - **Streaming**: Stream tokens via `stream=True` and Python `async` generators into FastAPI `StreamingResponse` (Server-Sent Events).

```python
from pydantic import BaseModel, Field
from openai import AsyncOpenAI


class StockIntent(BaseModel):
    action: str = Field(description="RESTOCK, RESERVE, or QUERY")
    sku: str | None = None
    confidence: float = Field(ge=0.0, le=1.0)


async def classify_intent(client: AsyncOpenAI, prompt: str) -> StockIntent:
    response = await client.beta.chat.completions.parse(
        model="gpt-4o-mini",
        temperature=0.0,
        messages=[
            {"role": "system", "content": "Extract inventory intent from user requests."},
            {"role": "user", "content": prompt},
        ],
        response_format=StockIntent,
    )
    parsed = response.choices[0].message.parsed
    if parsed is None:
        raise ValueError("Model returned refusal or empty structured output.")
    return parsed
```

### B. RAG (Retrieval-Augmented Generation)
- **Why RAG?**: Grounds LLM responses in private, up-to-date enterprise data (warehouse SOPs, supplier contracts, product specs) without retraining weights, reducing hallucinations and enabling source citations.
- **Ingestion Pipeline**:
  1. **Load**: Parse Markdown/PDF/CSV documents.
  2. **Chunk**: Split into overlapping chunks (e.g., recursive character or semantic chunking, ~300–800 tokens with 10–15% overlap) preserving metadata (`doc_id`, `section`, `page`).
  3. **Embed**: Generate dense vectors via OpenAI Embeddings API.
  4. **Index**: Store vectors + metadata in a vector store (in-memory numpy/cosine for learning -> `pgvector` / Qdrant / Chroma in production).
- **Retrieval & Generation**:
  - **Hybrid Search**: Combine dense vector similarity (semantic) with BM25/keyword matching (exact SKUs like `KB-001` often fail pure semantic search!).
  - **Reranking**: Score top-K candidates (e.g., top 20 -> top 5) before stuffing the context window.
  - **Grounded Prompting**: Instruct the model to answer *only* from provided `[source_id]` chunks and reply "I don't know" when evidence is missing.

### C. Agentic AI & Tool Calling
- **Workflow vs Agent**:
  - *Workflow*: Deterministic code orchestrates fixed LLM steps (prompt chaining, routing).
  - *Agent*: The LLM dynamically decides which tools to call, inspects observations, and loops until the task is complete (ReAct: Reason + Act).
- **Tool Calling Lifecycle**:
  1. Define tool schemas (JSON Schema / Pydantic parameters) with clear docstrings and strict descriptions.
  2. Send messages + `tools=[...]` to the LLM.
  3. If the model returns `tool_calls`, execute the Python functions safely (validating args, enforcing permissions/RBAC!).
  4. Append `{"role": "tool", "tool_call_id": ..., "content": ...}` and call the LLM again.
  5. Enforce `max_iterations` and token budgets to prevent infinite loops.
- **Guardrails & Human-in-the-Loop**: Require confirmation or deterministic policy checks before mutating state (e.g., issuing a large refund or deleting stock).

### D. Evaluation & LLM-as-a-Judge
- **Why Eval?**: Prompt tweaks and model upgrades cause silent regressions. Treat evals like unit/integration tests for AI behavior.
- **Golden Dataset**: Curated `(input, expected_facts / expected_tool_calls, reference_answer)` test cases stored in JSON/YAML and run via `pytest`.
- **Two Eval Layers**:
  1. **Deterministic Metrics**: JSON schema validity, tool-call accuracy, latency/cost budgets, Recall@K / MRR for retrieval.
  2. **LLM-as-a-Judge**: Use a strong model with a structured rubric and `temperature=0` to score outputs on a 1–5 scale (or binary pass/fail) with written reasoning *before* the score (Chain-of-Thought judging).
- **RAG Triad Metrics**:
  - **Context Relevance**: Are the retrieved chunks relevant to the query?
  - **Groundedness (Faithfulness)**: Are all claims in the answer supported by the retrieved context (no hallucinations)?
  - **Answer Relevance**: Does the final answer actually address the user's question?
- **Judge Pitfalls & Mitigations**:
  - *Position bias* (preferring the first answer in pairwise comparisons) -> Swap order and average/require consistency.
  - *Verbosity bias* (preferring longer answers) -> Explicitly penalize fluff in the rubric.
  - *Self-enhancement bias* -> Use a separate/stronger model family or calibrated human-labeled anchor examples.

---

## 2. Common Pitfalls & Anti-Patterns

- ❌ **Blocking the FastAPI Event Loop**: Calling synchronous `OpenAI()` inside `async def` endpoints freezes all concurrent requests. Always use `AsyncOpenAI`.
- ❌ **Pure Semantic Search for Exact Identifiers**: Searching for `"SKU KB-001"` with embeddings alone can miss exact matches; pair vector search with keyword/BM25 filtering.
- ❌ **Blindly Trusting LLM Tool Arguments**: Never execute raw SQL or unvalidated mutations from model tool calls—validate through Pydantic schemas and service-layer authorization.
- ❌ **Unbounded Agent Loops**: Running `while tool_calls:` without a `max_steps` cap causes runaway API bills.
- ❌ **Vibes-Based Prompt Engineering**: Changing prompts without a golden eval dataset and automated regression scores.

---

## 3. Interview Questions & Evaluation Criteria

1. **How does RAG differ from fine-tuning, and when would you choose each?**
   - *Model Answer*: RAG injects external, dynamic knowledge at inference time via retrieval—ideal for frequently changing data, strict source citations, and data access control. Fine-tuning updates model weights—best for teaching specialized tone, format, or domain-specific reasoning patterns rather than factual recall.
2. **Why can pure vector similarity fail on enterprise data like SKUs or error codes, and how do you fix it?**
   - *Model Answer*: Dense embeddings capture semantic meaning, not exact lexical tokens like `ERR-4092` or `KB-001`. Hybrid search (combining BM25/full-text lexical search with vector similarity via Reciprocal Rank Fusion) plus metadata filtering solves this.
3. **Explain the Tool Calling (Function Calling) loop in an Agentic AI system.**
   - *Model Answer*: The application sends the user prompt and JSON Schema tool definitions to the LLM. The LLM may return a structured `tool_call` request (name + JSON arguments) instead of final text. The application validates and executes the local function, appends the result as a `tool` message, and re-invokes the LLM until it produces a final answer or hits a step limit.
4. **What is the RAG Triad, and how does LLM-as-a-Judge evaluate it?**
   - *Model Answer*: The RAG Triad measures Context Relevance (query vs retrieved chunks), Groundedness/Faithfulness (answer vs retrieved chunks), and Answer Relevance (answer vs query). An LLM-as-a-Judge uses a deterministic (`temperature=0`), rubric-driven prompt and structured output schema to grade each dimension with reasoning, validated against human-labeled golden examples.
5. **What biases affect LLM-as-a-Judge, and how do you mitigate them?**
   - *Model Answer*: Position bias (mitigated by swapping A/B order), verbosity bias (mitigated by explicit conciseness rubrics), and self-preference bias (mitigated by calibrating against human ground truth and cross-model judging).

---

## 4. Trainee Doubts & Clarifications (Dynamically Updated)
- *(To be populated dynamically as trainee doubts are resolved by `python-clarifier`.)*

---

## 5. Code Review Findings & Best Practices (Dynamically Updated)
- *(To be populated dynamically as GenAI implementations are reviewed by `python-reviewer`.)*
