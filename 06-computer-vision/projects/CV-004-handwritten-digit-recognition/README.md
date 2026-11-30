# CV-004 · Handwritten Digit Recognition

**Level:** Beginner · **Prerequisites:** CV-001; basic ML (train/test split). · **Related papers:** –

## 1. What I will learn
Image classification workflow: train/test split, a scikit-learn baseline, a small neural network, confusion matrix.

## 2. Tech stack and why
**Python, scikit-learn, PyTorch, Matplotlib**: scikit-learn gives a fast baseline; PyTorch is the main deep-learning framework used in research.

## 3. Environment
Local CPU or Google Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[MNIST (Hugging Face)](https://huggingface.co/datasets/ylecun/mnist). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Load MNIST, visualise samples and class balance
2. Baseline: logistic regression / SVM with scikit-learn
3. Small CNN in PyTorch; plot training curves
4. Confusion matrix, error analysis and a draw-a-digit demo

## 6. Testing checklist
- [ ] Fixed random seed gives repeatable results
- [ ] Model accuracy reported on the test set only
- [ ] Demo predicts on your own handwriting

## 7. Evaluation metrics
Test accuracy (aim > 98% for the CNN), confusion matrix.

## 8. Expected final output
Notebook + trained model + README with results table.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try data augmentation
- Export the model to ONNX
