# CV-013 · Human Action Recognition on UCF101

**Level:** Advanced · **Prerequisites:** CV-006, CV-012. · **Related papers:** –

## 1. What I will learn
Video classification, frame sampling, 3D convolutions, fine-tuning a pretrained video model.

## 2. Tech stack and why
**Python, PyTorch, torchvision video models**: torchvision provides pretrained video models (e.g. R3D-18) you can fine-tune on a subset.

## 3. Environment
Kaggle or Colab (GPU); use a 10-class subset to fit free limits.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[UCF101](https://www.crcv.ucf.edu/data/UCF101.php). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Build a 10-class subset and a frame-sampling loader
2. Baseline: classify single frames with a 2D CNN
3. Fine-tune a pretrained 3D CNN
4. Compare 2D vs 3D results and analyse confusions

## 6. Testing checklist
- [ ] Official train/test split used
- [ ] Clips from the same group never in both train and test
- [ ] Loader returns correct tensor shape

## 7. Evaluation metrics
Top-1 accuracy on the subset, confusion matrix.

## 8. Expected final output
Report comparing frame-based and video-based models.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Use pose sequences from CV-011 as features
