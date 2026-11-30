# LLM-007 · RAG Evaluation and Reranking Lab

**Level:** Intermediate · **Prerequisites:** LLM-006. · **Related papers:** [P11](../../../09-research-papers/reading-notes/P11.md)

## 1. What I will learn
Retrieval metrics, answer faithfulness, rerankers, systematic experiment tracking.

## 2. Tech stack and why
**Python, sentence-transformers (cross-encoder reranker), Ragas (optional), pandas**: A cross-encoder reranker is a standard way to improve retrieval; Ragas gives ready-made RAG metrics.

## 3. Environment
Local or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
50 question/answer/source triples you write for your papers. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Build the evaluation set
2. Measure retrieval hit rate and MRR for chunk sizes 256/512/1024
3. Add a reranker and re-measure
4. Results table + recommendation written up

## 6. Testing checklist
- [ ] Evaluation set kept fixed across runs
- [ ] Each experiment logged with settings
- [ ] Same LLM and prompt for fair comparison

## 7. Evaluation metrics
Hit rate@K, MRR, faithfulness score.

## 8. Expected final output
Experiment report showing which settings work best and why.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Write it up as a blog post
