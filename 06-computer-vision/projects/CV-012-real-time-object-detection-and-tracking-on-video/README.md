# CV-012 · Real-Time Object Detection and Tracking on Video

**Level:** Advanced · **Prerequisites:** CV-008. · **Related papers:** [P04](../../../09-research-papers/reading-notes/P04.md)

## 1. What I will learn
Multi-object tracking, track IDs, line-crossing counts, speed vs accuracy trade-offs.

## 2. Tech stack and why
**Python, Ultralytics YOLO with built-in tracker (ByteTrack), OpenCV**: Ultralytics combines a COCO-pretrained detector with tracking in a few lines, so you can focus on the logic.

## 3. Environment
Local (CPU, slower) or Colab/Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[COCO-pretrained weights + your own traffic/street videos](https://cocodataset.org/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Detect objects on a video file
2. Track objects with persistent IDs
3. Count objects crossing a line; save a summary CSV
4. Benchmark FPS for two model sizes

## 6. Testing checklist
- [ ] IDs stay stable for a person walking across the frame
- [ ] Counts match a manual count on a short clip
- [ ] CSV summary written correctly

## 7. Evaluation metrics
Counting accuracy, FPS, ID switches observed.

## 8. Expected final output
Annotated output video + counting report.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Heatmap of movement
- Deploy as a small FastAPI service (you already know FastAPI)
