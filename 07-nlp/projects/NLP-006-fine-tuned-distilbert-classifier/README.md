# NLP-006 · Fine-tuned DistilBERT Classifier

**Level:** Intermediate · **Prerequisites:** NLP-003, reading P08 (Transformer) and P09 (BERT). · **Related papers:** [P08](../../../09-research-papers/reading-notes/P08.md), [P09](../../../09-research-papers/reading-notes/P09.md)

## 1. What I will learn
Transformers, tokenisers, fine-tuning with the Hugging Face Trainer, comparing against classic baselines.

## 2. Tech stack and why
**Python, Hugging Face Transformers, Datasets, Evaluate**: The Hugging Face ecosystem is the standard way to fine-tune pretrained language models.

## 3. Environment
Google Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[IMDb (Hugging Face)](https://huggingface.co/datasets/stanfordnlp/imdb). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Tokenise data and inspect token lengths
2. Fine-tune DistilBERT with the Trainer
3. Compare with your NLP-003 TF-IDF baseline
4. Push the model and a model card to the Hugging Face Hub

## 6. Testing checklist
- [ ] Max sequence length chosen from data
- [ ] Evaluation on the test split only
- [ ] Model card lists data, metrics, limitations

## 7. Evaluation metrics
Accuracy, F1, training time.

## 8. Expected final output
Model on the Hugging Face Hub + comparison table.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try LoRA fine-tuning (links to LLM-014)
