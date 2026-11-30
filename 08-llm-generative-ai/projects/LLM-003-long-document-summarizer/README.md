# LLM-003 · Long Document Summarizer

**Level:** Beginner · **Prerequisites:** LLM-002. · **Related papers:** –

## 1. What I will learn
Context windows, chunking, map-reduce and refine summarisation.

## 2. Tech stack and why
**Python, Ollama, pypdf**: Doing chunking yourself (no framework) teaches why frameworks exist.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
5 long PDFs (lecture notes, papers from your reading list). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Extract and clean text from PDFs
2. Chunk by tokens with overlap
3. Map-reduce summary vs single-pass summary
4. Compare quality and time; README with examples

## 6. Testing checklist
- [ ] Chunks never exceed the model's limit
- [ ] Handles scanned (image-only) PDFs gracefully
- [ ] Same input gives logged settings

## 7. Evaluation metrics
Human rating (1–5) of coverage and faithfulness; time taken.

## 8. Expected final output
Summariser CLI used to pre-read your research papers.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Compare against NLP-008 summaries with ROUGE
