# CV-016 · Visual Question Answering Assistant

**Level:** Advanced · **Prerequisites:** CV-015, LLM-004. · **Related papers:** [P24](../../../09-research-papers/reading-notes/P24.md)

## 1. What I will learn
Vision-language models, prompting with images, evaluating VLM answers, running models locally.

## 2. Tech stack and why
**Python, Ollama (a LLaVA-family vision model), Gradio**: Ollama runs open vision-language models locally for free, so no paid API is required.

## 3. Environment
Local (8+ GB RAM; GPU helps) or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your own images + 30 hand-written question/answer pairs for evaluation. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Run a local vision-language model and ask questions about images
2. Build a Gradio app with image upload and chat
3. Create a 30-question test set and score answers
4. Write up strengths, failures and hallucination examples

## 6. Testing checklist
- [ ] App handles large images by resizing
- [ ] Evaluation script is repeatable
- [ ] Failure cases documented

## 7. Evaluation metrics
Answer accuracy on your test set (manual or rubric-based).

## 8. Expected final output
Demo + evaluation report.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Combine with OCR from CV-010 for documents
- Add retrieval over an image collection
