# NLP-007 · Semantic Search Engine for Research Abstracts

**Level:** Intermediate · **Prerequisites:** NLP-004. · **Related papers:** [P10](../../../09-research-papers/reading-notes/P10.md)

## 1. What I will learn
Sentence embeddings, cosine similarity, vector indexes, retrieval evaluation.

## 2. Tech stack and why
**Python, sentence-transformers, FAISS or Chroma, Streamlit**: Sentence-BERT models give strong sentence embeddings; FAISS/Chroma provide fast nearest-neighbour search.

## 3. Environment
Local or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[arXiv summarization dataset (abstracts; Hugging Face)](https://huggingface.co/datasets/ccdv/arxiv-summarization). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Embed 10,000 abstracts
2. Build a vector index and a search function
3. Create 30 test queries with relevant papers; measure Recall@K
4. Streamlit search app

## 6. Testing checklist
- [ ] Same embedding model for queries and documents
- [ ] Recall@K script repeatable
- [ ] Empty query handled

## 7. Evaluation metrics
Recall@5, MRR.

## 8. Expected final output
Search app for papers: also useful for your own research.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add keyword (BM25) + vector hybrid search
- This becomes the retriever in LLM-006
