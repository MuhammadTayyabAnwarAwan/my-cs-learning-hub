# NLP-003 · Movie Review Sentiment Analyzer

**Level:** Beginner · **Prerequisites:** NLP-002. · **Related papers:** –

## 1. What I will learn
Binary text classification on longer documents, n-gram features, error analysis.

## 2. Tech stack and why
**Python, scikit-learn, pandas**: A strong TF-IDF baseline is the reference point for the transformer model in NLP-006.

## 3. Environment
Local Windows.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[IMDb Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Load and clean reviews (HTML tags)
2. TF-IDF with unigrams vs bigrams; compare models
3. Error analysis: sarcasm, negation, mixed reviews
4. Save the best model and write a results table

## 6. Testing checklist
- [ ] Official train/test split used
- [ ] Results reproducible with a seed
- [ ] Error analysis covers at least 20 examples

## 7. Evaluation metrics
Accuracy, F1.

## 8. Expected final output
Baseline results table reused in NLP-006.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add aspect-based sentiment
