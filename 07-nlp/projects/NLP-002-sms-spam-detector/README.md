# NLP-002 · SMS Spam Detector

**Level:** Beginner · **Prerequisites:** NLP-001. · **Related papers:** –

## 1. What I will learn
Bag of Words, TF-IDF, Naive Bayes, logistic regression, precision/recall for imbalanced classes.

## 2. Tech stack and why
**Python, scikit-learn, Streamlit**: scikit-learn pipelines make vectorisers and classifiers easy to compare.

## 3. Environment
Local Windows.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[SMS Spam Collection (UCI)](https://archive.ics.uci.edu/dataset/228/sms+spam+collection). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Explore the data and class imbalance
2. BoW vs TF-IDF with Naive Bayes and logistic regression
3. Tune with cross-validation; pick a threshold
4. Streamlit app that explains which words drove the prediction

## 6. Testing checklist
- [ ] Stratified split
- [ ] Vectoriser fitted on training data only
- [ ] App handles empty input

## 7. Evaluation metrics
Precision, recall, F1 for the spam class; ROC-AUC.

## 8. Expected final output
Deployed spam-checker app.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add a confusion-matrix page
- Try a small transformer later (NLP-006)
