# NLP-009 · Extractive Question Answering

**Level:** Advanced · **Prerequisites:** NLP-006. · **Related papers:** [P09](../../../09-research-papers/reading-notes/P09.md)

## 1. What I will learn
Span extraction, QA fine-tuning, Exact Match and F1 metrics.

## 2. Tech stack and why
**Python, Hugging Face Transformers, Datasets, Evaluate**: The SQuAD task is the standard way to learn QA fine-tuning.

## 3. Environment
Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[SQuAD v1.1 (Hugging Face)](https://huggingface.co/datasets/rajpurkar/squad). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Preprocess contexts with stride for long passages
2. Fine-tune DistilBERT for QA
3. Evaluate EM and F1 on the validation set
4. Demo: answer questions about your own text

## 6. Testing checklist
- [ ] Answer spans mapped back correctly
- [ ] Evaluation uses the official metric
- [ ] No-answer behaviour documented

## 7. Evaluation metrics
Exact Match, F1.

## 8. Expected final output
QA model + demo; compare later with LLM-004 RAG answers.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try SQuAD 2.0 (unanswerable questions)
