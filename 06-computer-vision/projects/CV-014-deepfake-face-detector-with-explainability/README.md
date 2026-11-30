# CV-014 · Deepfake Face Detector with Explainability

**Level:** Advanced · **Prerequisites:** CV-006, CV-007. · **Related papers:** [P20](../../../09-research-papers/reading-notes/P20.md), [P03](../../../09-research-papers/reading-notes/P03.md)

## 1. What I will learn
Binary image forensics, dataset bias, cross-dataset evaluation, explainability with Grad-CAM.

## 2. Tech stack and why
**Python, PyTorch, timm or torchvision, Grad-CAM**: Fine-tuning a pretrained CNN is a strong baseline in deepfake detection research; Grad-CAM shows what it relies on.

## 3. Environment
Kaggle (GPU, dataset hosted there).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[140k Real and Fake Faces (Kaggle)](https://www.kaggle.com/datasets/xhlulu/140k-real-and-fake-faces). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Train a baseline real/fake classifier
2. Evaluate with AUC, accuracy and a confusion matrix
3. Grad-CAM analysis: what artefacts does the model use?
4. Write a mini research report: method, results, limitations, future work

## 6. Testing checklist
- [ ] No identity overlap between splits where possible
- [ ] Threshold chosen on validation, not test
- [ ] Report includes failure cases

## 7. Evaluation metrics
ROC-AUC, accuracy, precision/recall.

## 8. Expected final output
Mini research report (PDF/Markdown) + code: a strong portfolio piece for research positions.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Test on frames from FaceForensics++ (request access) for cross-dataset evaluation
- Turn the report into a workshop-paper draft
