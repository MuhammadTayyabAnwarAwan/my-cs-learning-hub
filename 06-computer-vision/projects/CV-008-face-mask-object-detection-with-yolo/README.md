# CV-008 · Face Mask Object Detection with YOLO

**Level:** Intermediate · **Prerequisites:** CV-006. · **Related papers:** [P04](../../../09-research-papers/reading-notes/P04.md), [P05](../../../09-research-papers/reading-notes/P05.md)

## 1. What I will learn
Object detection, bounding boxes, IoU, mAP, dataset formats (Pascal VOC to YOLO), fine-tuning YOLO.

## 2. Tech stack and why
**Python, Ultralytics YOLO, OpenCV**: Ultralytics provides well-maintained YOLO training and evaluation with very little boilerplate.

## 3. Environment
Google Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[Face Mask Detection (Kaggle)](https://www.kaggle.com/datasets/andrewmvd/face-mask-detection). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Convert Pascal VOC XML annotations to YOLO format
2. Fine-tune a small YOLO model; read the training curves
3. Evaluate mAP@0.5 and mAP@0.5:0.95; inspect false positives
4. Video inference demo

## 6. Testing checklist
- [ ] Annotation conversion verified by drawing boxes on 10 images
- [ ] Train/val/test split has no overlap
- [ ] Inference on a video runs end to end

## 7. Evaluation metrics
mAP@0.5, mAP@0.5:0.95, precision, recall.

## 8. Expected final output
Trained model, metrics table and demo GIF.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Compare two YOLO model sizes (speed vs accuracy)
- Export to ONNX
