# LLM-006 · Document RAG Application with Citations

**Level:** Intermediate · **Prerequisites:** LLM-005; read P16 (RAG). · **Related papers:** [P11](../../../09-research-papers/reading-notes/P11.md)

## 1. What I will learn
Retrieval-augmented generation end to end: chunking strategy, retrieval, prompt assembly, citations.

## 2. Tech stack and why
**Python, Chroma, Ollama, FastAPI, Streamlit**: FastAPI (which you already know) serves the RAG backend; Streamlit is the front end.

## 3. Environment
Local; optional free deployment of the UI.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[Your 24 reading-list papers (PDFs from arXiv)](https://arxiv.org/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Ingestion pipeline: PDF to chunks with metadata
2. Retriever + generator with source citations
3. FastAPI endpoints and a Streamlit UI
4. Docker Compose to run everything with one command

## 6. Testing checklist
- [ ] Every answer cites at least one chunk
- [ ] API has health and query endpoints with tests
- [ ] Docker build works from a clean clone

## 7. Evaluation metrics
Answer correctness on 30 questions, citation precision.

## 8. Expected final output
'Ask my research papers' app: a strong portfolio project.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add reranking (LLM-007)
- Add conversation memory
