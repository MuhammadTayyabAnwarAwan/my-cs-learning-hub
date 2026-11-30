# CV-009 · Pet Segmentation with U-Net

**Level:** Intermediate · **Prerequisites:** CV-005. · **Related papers:** [P07](../../../09-research-papers/reading-notes/P07.md), [P13](../../../09-research-papers/reading-notes/P13.md)

## 1. What I will learn
Semantic segmentation, encoder-decoder networks, skip connections, Dice and IoU metrics.

## 2. Tech stack and why
**Python, PyTorch, torchvision**: Implementing U-Net yourself in PyTorch teaches the architecture from the paper.

## 3. Environment
Google Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[Oxford-IIIT Pet trimap masks (TensorFlow Datasets page)](https://www.tensorflow.org/datasets/catalog/oxford_iiit_pet). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Load images and masks; visualise overlays
2. Implement U-Net from the paper's diagram
3. Train with Dice + cross-entropy loss
4. Evaluate IoU/Dice and show predictions

## 6. Testing checklist
- [ ] Model output shape equals mask shape
- [ ] Overfits a 10-image subset
- [ ] Masks align with images after resizing

## 7. Evaluation metrics
Mean IoU, Dice score.

## 8. Expected final output
U-Net implementation with a results gallery.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Compare with a pretrained segmentation model
- Try Mask R-CNN for instance segmentation
