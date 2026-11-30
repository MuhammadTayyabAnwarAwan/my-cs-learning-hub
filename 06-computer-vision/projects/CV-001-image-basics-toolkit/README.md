# CV-001 · Image Basics Toolkit

**Level:** Beginner · **Prerequisites:** Basic Python, NumPy arrays. · **Related papers:** –

## 1. What I will learn
How images are stored as NumPy arrays; reading, writing, resizing, cropping, rotating; colour spaces (BGR, RGB, HSV, grayscale); histograms.

## 2. Tech stack and why
**Python, OpenCV, NumPy, Matplotlib**: OpenCV is the standard library for classic image processing; NumPy is how OpenCV stores images; Matplotlib shows results.

## 3. Environment
Local Windows (CPU is enough).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your own photos (5–10 JPGs) placed in data/. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Load, show and save images; print shape, dtype and pixel values
2. Resize, crop, rotate and flip; write a reusable function for each
3. Convert between BGR, RGB, HSV and grayscale; plot colour histograms
4. Command-line tool: `python main.py --op resize --input data/x.jpg` with README screenshots

## 6. Testing checklist
- [ ] Every operation keeps the expected output shape
- [ ] Tool exits with a clear error for a missing file
- [ ] Run on 5 different images

## 7. Evaluation metrics
Correct output shapes; runs on all sample images without errors.

## 8. Expected final output
A CLI tool plus a README with before/after images.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add batch processing of a whole folder
- Add a Streamlit web UI
