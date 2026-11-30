# CV-003 · Document Scanner

**Level:** Beginner · **Prerequisites:** CV-002. · **Related papers:** –

## 1. What I will learn
Contours, edge detection, perspective transform, adaptive thresholding.

## 2. Tech stack and why
**Python, OpenCV, NumPy**: All steps (edges, contours, warp) are classic OpenCV operations; no deep learning needed.

## 3. Environment
Local Windows.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
10 photos of documents taken with your phone at different angles. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Detect the page outline with Canny + contours
2. Order the four corners and apply a perspective warp
3. Clean the scan with adaptive thresholding
4. Process a folder of photos and save PDFs

## 6. Testing checklist
- [ ] Corners found on at least 8 of 10 photos
- [ ] Output is upright and readable
- [ ] Graceful message when no page is found

## 7. Evaluation metrics
Detection success rate over your test photos.

## 8. Expected final output
Script that turns phone photos into clean scanned pages.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Feed the output into CV-010 OCR
- Add a mobile-friendly Streamlit page
