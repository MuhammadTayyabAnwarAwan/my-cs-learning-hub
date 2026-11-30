# CV-002 · Photo Filter and Enhancement Studio

**Level:** Beginner · **Prerequisites:** CV-001. · **Related papers:** –

## 1. What I will learn
Convolution, kernels, blurring, sharpening, edge detection (Sobel, Canny), thresholding, histogram equalisation and CLAHE.

## 2. Tech stack and why
**Python, OpenCV, NumPy, Streamlit**: OpenCV provides fast filters; Streamlit turns the script into a shareable web app with very little code.

## 3. Environment
Local Windows.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your own photos, including some dark/low-contrast ones. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Implement a 3x3 convolution by hand with NumPy and compare to cv2.filter2D
2. Blur, sharpen, Sobel and Canny filters with adjustable parameters
3. Enhancement: histogram equalisation vs CLAHE on dark images
4. Streamlit app with sliders, side-by-side view and download button

## 6. Testing checklist
- [ ] Your manual convolution matches OpenCV within a small tolerance
- [ ] App handles PNG and JPG
- [ ] Parameters at extreme values do not crash

## 7. Evaluation metrics
Max absolute difference between manual and OpenCV convolution; visual before/after comparison.

## 8. Expected final output
Deployed Streamlit app (Streamlit Community Cloud) linked in the README.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add cartoon and pencil-sketch effects
- Add face blurring for privacy
