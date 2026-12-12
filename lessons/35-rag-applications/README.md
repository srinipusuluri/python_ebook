# Lesson 35: RAG Applications

**Phase:** Phase 4 – Python for AI Engineering

## Learning objectives
- Understand retrieval-augmented generation.
- Build ingestion, chunking, embedding, storage, retrieval, and generation pipelines.
- Evaluate quality and secure enterprise retrieval.

## Core concepts

### RAG architecture
Ingestion prepares knowledge; retrieval finds relevant content; generation uses retrieved context to answer.

### Ingestion
Load PDFs, web pages, CSVs, databases, and enterprise documents. Apply OCR when needed.

### Chunking
Fixed-size, recursive, semantic, and parent-child chunking trade off context, precision, and metadata.

### Embeddings and vector stores
Create embeddings and store them in Chroma, FAISS, Pinecone, Weaviate, pgvector, or other supported stores.

### Retrieval
Use similarity search, metadata filters, BM25, hybrid retrieval, query rewriting, and reranking.

### Advanced RAG
Multi-query, HyDE, Graph RAG, Agentic RAG, contextual retrieval, and corrective retrieval address different failure modes.

### Evaluation
Measure context precision, context recall, faithfulness, answer relevance, hit rate, latency, and cost.

### Enterprise security
Enforce document-level permissions before content reaches the model. Treat retrieved content as untrusted.

## Run the example

```bash
python lesson.py
```

## Practical project

Build an Enterprise Salesforce RAG Knowledge Assistant with document ingestion, hybrid retrieval, reranking, access control, source citations, and evaluation.

Starter: `project_starter.py`

## Knowledge check

1. What is the purpose of chunking?
2. What does reranking improve?
3. Why enforce document permissions before generation?

## Homework

Build a RAG application over at least 20 documents and evaluate retrieval quality, groundedness, latency, and access controls.

## Dependencies

Use Python 3.11+. See the phase-specific requirements files in the repository root.
