# CV-010 · OCR Receipt Text Extractor

**Level:** Intermediate · **Prerequisites:** CV-003. · **Related papers:** –

## 1. What I will learn
OCR pipelines, preprocessing for text, structured extraction with regex, evaluation with character error rate.

## 2. Tech stack and why
**Python, EasyOCR, OpenCV**: EasyOCR works out of the box on CPU or GPU; reuse your CV-003 scanner for preprocessing.

## 3. Environment
Local Windows or Colab.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
20 receipts/documents you photograph yourself (label the text by hand). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Run EasyOCR on clean and noisy images
2. Add CV-003 preprocessing and compare
3. Extract fields (date, total, store) with regex
4. Measure character error rate on your labelled set

## 6. Testing checklist
- [ ] Field extraction tested on every labelled receipt
- [ ] Handles rotated images
- [ ] Empty image gives empty result, not a crash

## 7. Evaluation metrics
Character error rate (CER), field extraction accuracy.

## 8. Expected final output
CLI or Streamlit app that turns a receipt photo into JSON.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try Tesseract and compare
- Send OCR text to an LLM to structure it (links to LLM track)
