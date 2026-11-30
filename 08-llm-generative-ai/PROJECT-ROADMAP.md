# LLM and Generative AI: Project Roadmap

Build in this order. Each project depends on the ones listed in *Prerequisites*.

| ID | Project | Level | Depends on | Papers |
|---|---|---|---|---|
| LLM-001 | [Hello LLM: Local Chat CLI](projects/LLM-001-hello-llm-local-chat-cli/README.md) | Beginner | – | – |
| LLM-002 | [Prompt Engineering Playground](projects/LLM-002-prompt-engineering-playground/README.md) | Beginner | LLM-001 | P14 |
| LLM-003 | [Long Document Summarizer](projects/LLM-003-long-document-summarizer/README.md) | Beginner | LLM-002 | – |
| LLM-004 | [Chat with a PDF (no framework)](projects/LLM-004-chat-with-a-pdf-no-framework/README.md) | Intermediate | LLM-003 | – |
| LLM-005 | [Embeddings and Semantic Search](projects/LLM-005-embeddings-and-semantic-search/README.md) | Intermediate | LLM-004 | P10 |
| LLM-006 | [Document RAG Application with Citations](projects/LLM-006-document-rag-application-with-citations/README.md) | Intermediate | LLM-005 | P11 |
| LLM-007 | [RAG Evaluation and Reranking Lab](projects/LLM-007-rag-evaluation-and-reranking-lab/README.md) | Intermediate | LLM-006 | P11 |
| LLM-008 | [Tool-Calling Assistant](projects/LLM-008-tool-calling-assistant/README.md) | Intermediate | LLM-002 | P18 |
| LLM-009 | [Rebuild RAG with LangChain](projects/LLM-009-rebuild-rag-with-langchain/README.md) | Intermediate | LLM-006, LLM-008 | – |
| LLM-010 | [LangGraph Study Workflow](projects/LLM-010-langgraph-study-workflow/README.md) | Advanced | LLM-009 | – |
| LLM-011 | [ReAct Research Agent](projects/LLM-011-react-research-agent/README.md) | Advanced | LLM-008, LLM-010 | P17 |
| LLM-012 | [MCP Server for Your Learning Hub](projects/LLM-012-mcp-server-for-your-learning-hub/README.md) | Advanced | LLM-008 | – |
| LLM-013 | [Multi-Agent Literature Review Assistant](projects/LLM-013-multi-agent-literature-review-assistant/README.md) | Advanced | LLM-011, LLM-007 | P17, P11 |
| LLM-014 | [LoRA Fine-Tuning a Small Language Model](projects/LLM-014-lora-fine-tuning-a-small-language-model/README.md) | Advanced | NLP-006, LLM-007 | P19, P21 |
