# LLM-004 · Chat with a PDF (no framework)

**Level:** Intermediate · **Prerequisites:** LLM-003. · **Related papers:** –

## 1. What I will learn
Grounding answers in a document, simple keyword retrieval, citing sources, refusing when unsure.

## 2. Tech stack and why
**Python, Ollama, pypdf, Streamlit**: Building it without LangChain shows exactly what RAG frameworks automate.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
One of your course PDFs + 20 test questions you write. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Keyword-based chunk retrieval
2. Prompt that answers only from retrieved text with page citations
3. Streamlit chat UI
4. Evaluate on 20 questions: correct, partially correct, hallucinated

## 6. Testing checklist
- [ ] Answers include page numbers
- [ ] Says 'not found' for out-of-document questions
- [ ] Evaluation recorded in a CSV

## 7. Evaluation metrics
Answer accuracy, citation accuracy, hallucination count.

## 8. Expected final output
Study assistant for your university notes.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Replace keyword retrieval with embeddings (LLM-005)
