# CV-007 · Face Detection and Facial Emotion Recognition

**Level:** Intermediate · **Prerequisites:** CV-006. · **Related papers:** –

## 1. What I will learn
Face detection, cropping and alignment, classification of facial expressions, real-time webcam inference.

## 2. Tech stack and why
**Python, MediaPipe (face detection), PyTorch, OpenCV**: MediaPipe gives a fast pretrained face detector; PyTorch trains the emotion classifier; OpenCV handles the webcam.

## 3. Environment
Train on Colab; run the demo locally on Windows with a webcam.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[FER-2013 (Kaggle)](https://www.kaggle.com/datasets/msambare/fer2013). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Real-time face detection from webcam
2. Train an emotion classifier on FER-2013
3. Combine: detect, crop, classify on live video with FPS counter
4. Evaluate and discuss bias and limitations

## 6. Testing checklist
- [ ] Works with 0, 1 and several faces
- [ ] FPS measured and reported
- [ ] Per-class accuracy reported

## 7. Evaluation metrics
Test accuracy, per-class F1, frames per second.

## 8. Expected final output
Real-time demo video (GIF) + README with limitations section.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add face blurring mode
- Quantise the model for faster CPU inference
