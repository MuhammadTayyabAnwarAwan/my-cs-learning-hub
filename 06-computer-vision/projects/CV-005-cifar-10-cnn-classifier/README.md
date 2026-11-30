# CV-005 · CIFAR-10 CNN Classifier

**Level:** Intermediate · **Prerequisites:** CV-004. · **Related papers:** [P01](../../../09-research-papers/reading-notes/P01.md)

## 1. What I will learn
Building CNNs from scratch, data augmentation, batch normalisation, dropout, learning-rate schedules, overfitting.

## 2. Tech stack and why
**Python, PyTorch, torchvision, Matplotlib**: torchvision includes CIFAR-10 loaders and transforms; PyTorch gives full control for experiments.

## 3. Environment
Google Colab or Kaggle (free GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Data pipeline with augmentation; show augmented samples
2. Baseline CNN; log training/validation curves
3. Add batch norm, dropout and a scheduler; compare runs in a table
4. Final evaluation, per-class accuracy and failure gallery

## 6. Testing checklist
- [ ] Training loss decreases on a tiny subset (overfit test)
- [ ] Validation set kept separate from test set
- [ ] Results table reproducible with a seed

## 7. Evaluation metrics
Test accuracy (aim > 85%), per-class accuracy.

## 8. Expected final output
Repository with experiments table and trained weights link.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Implement a small ResNet block (ties to the ResNet paper)
- Track experiments with Weights & Biases (free tier)
