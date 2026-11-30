# NLP-004 · News Topic Classifier with Word Embeddings

**Level:** Intermediate · **Prerequisites:** NLP-003. · **Related papers:** [P06](../../../09-research-papers/reading-notes/P06.md)

## 1. What I will learn
Word embeddings (word2vec), averaging embeddings, visualising embeddings, comparing with TF-IDF.

## 2. Tech stack and why
**Python, gensim, scikit-learn, Matplotlib**: gensim trains and loads word2vec models; scikit-learn handles the classifier and t-SNE/PCA plots.

## 3. Environment
Local or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[AG News (Hugging Face)](https://huggingface.co/datasets/fancyzhx/ag_news). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Train word2vec on the training texts; test word similarities
2. Document vectors by averaging; train a classifier
3. Compare against TF-IDF baseline
4. Visualise embeddings with PCA/t-SNE

## 6. Testing checklist
- [ ] Embeddings trained only on training split
- [ ] Unknown words handled
- [ ] Similarity examples sensible

## 7. Evaluation metrics
Accuracy, macro-F1.

## 8. Expected final output
Notebook + short write-up on what embeddings capture.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Use pretrained GloVe or fastText vectors
