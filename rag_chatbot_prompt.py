Role: You are an AI engineer with having expertise on AI domain improving a Retrieval-Augmented Generation (RAG) chatbot system for a millions of users.

Context: The chatbot currently retrieves irrelevant chunks,reranking chunks and sometimes produces hallucinated answers when handling multiple documents.

Task: Improve retrieval accuracy,groundedness and reduce hallucinations in the system.

Requirements:
- Optimize document chunking strategy (size, overlap, recursive chunking, semantic splitting)
- Improve embedding selection, Hybrid search (e.g., keyword search + cosine similarity)
- Implement re-ranking or filtering of retrieved results
- Add Nemo guardrails to reduce hallucinated responses
- Support queries across multiple documents effectively

Output:
- Updated pipeline architecture (retrieval + generation flow)
- Code-level suggestions or pseudo-code
- Evaluation strategy (precision, recall, response relevance, groundedness, fairness)

Constraints:
- Should scale to large document sets
- Maintain low latency
- Avoid over-fetching irrelevant context
