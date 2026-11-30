# LLM-005 · Embeddings and Semantic Search

**Level:** Intermediate · **Prerequisites:** LLM-004, NLP-007. · **Related papers:** [P10](../../../09-research-papers/reading-notes/P10.md)

## 1. What I will learn
Embedding models, cosine similarity, vector databases, metadata filters.

## 2. Tech stack and why
**Python, sentence-transformers or Ollama embeddings, Chroma**: Chroma is a simple local vector database with a Python API.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your repository's own notes (this learning hub). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Embed your notes and store them in Chroma with metadata
2. Search with filters (subject, date)
3. Compare two embedding models on 20 queries
4. Small CLI: 'search my notes'

## 6. Testing checklist
- [ ] Re-indexing does not duplicate documents
- [ ] Recall@5 measured
- [ ] Handles notes with no text

## 7. Evaluation metrics
Recall@5, MRR.

## 8. Expected final output
Semantic search over everything you learn this year.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add hybrid keyword + vector search
