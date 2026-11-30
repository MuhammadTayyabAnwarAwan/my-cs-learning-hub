# LLM-009 · Rebuild RAG with LangChain

**Level:** Intermediate · **Prerequisites:** LLM-006, LLM-008. · **Related papers:** –

## 1. What I will learn
LangChain components: loaders, splitters, retrievers, chains; when a framework helps and when it hurts.

## 2. Tech stack and why
**Python, LangChain, Chroma, Ollama**: You already built RAG by hand, so you can judge what LangChain adds.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Same paper collection as LLM-006. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Re-implement LLM-006 with LangChain
2. Compare code size, speed and answer quality
3. Add a retriever with metadata filters
4. Write 'hand-built vs LangChain' comparison notes

## 6. Testing checklist
- [ ] Same evaluation set as LLM-007
- [ ] Pinned package versions in requirements.txt
- [ ] Works from a clean environment

## 7. Evaluation metrics
Same metrics as LLM-007 for a fair comparison.

## 8. Expected final output
Comparison write-up: valuable for interviews.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add streaming responses
