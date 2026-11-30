# NLP-001 · Text Preprocessing Pipeline

**Level:** Beginner · **Prerequisites:** Python basics. · **Related papers:** –

## 1. What I will learn
Tokenisation, lower-casing, stop words, stemming vs lemmatisation, n-grams, word frequency analysis.

## 2. Tech stack and why
**Python, NLTK, spaCy, Matplotlib**: NLTK is good for learning the classic steps; spaCy shows how production pipelines do them.

## 3. Environment
Local Windows.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[20 Newsgroups (Hugging Face copy)](https://huggingface.co/datasets/SetFit/20_newsgroups). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Write your own regex tokeniser and compare with NLTK and spaCy
2. Stemming vs lemmatisation table on 50 words
3. Reusable `preprocess()` function with options and unit tests
4. Word-frequency and n-gram report per newsgroup

## 6. Testing checklist
- [ ] Unit tests for punctuation, numbers, URLs and empty text
- [ ] Pipeline is deterministic
- [ ] Runs on 1,000 documents in reasonable time

## 7. Evaluation metrics
Unit test pass rate; vocabulary size before/after cleaning.

## 8. Expected final output
Reusable preprocessing module used by later NLP projects.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Package it as a pip-installable module
