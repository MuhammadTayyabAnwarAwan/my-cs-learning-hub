# NLP-005 · Named Entity Recognition

**Level:** Intermediate · **Prerequisites:** NLP-004. · **Related papers:** –

## 1. What I will learn
Sequence labelling, BIO tags, token-level vs entity-level evaluation, spaCy training.

## 2. Tech stack and why
**Python, spaCy, seqeval**: spaCy has a full training pipeline for NER; seqeval gives standard entity-level scores.

## 3. Environment
Local or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[CoNLL-2003 (Hugging Face)](https://huggingface.co/datasets/eriktks/conll2003). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Understand BIO tagging; convert data to spaCy format
2. Evaluate a pretrained spaCy model
3. Train/fine-tune on CoNLL-2003
4. Entity-level evaluation and error analysis

## 6. Testing checklist
- [ ] Tag alignment verified on samples
- [ ] Entity-level F1 computed with seqeval
- [ ] Inference works on new sentences

## 7. Evaluation metrics
Entity-level precision, recall, F1.

## 8. Expected final output
NER model + demo on news text.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Fine-tune a BERT token classifier and compare
