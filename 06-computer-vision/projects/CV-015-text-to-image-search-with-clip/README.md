# CV-015 · Text-to-Image Search with CLIP

**Level:** Advanced · **Prerequisites:** CV-006, NLP-007. · **Related papers:** [P16](../../../09-research-papers/reading-notes/P16.md)

## 1. What I will learn
Multimodal embeddings, zero-shot classification, vector search over images.

## 2. Tech stack and why
**Python, Hugging Face Transformers (CLIP), FAISS or Chroma, Gradio**: CLIP maps images and text into one embedding space; a vector index makes search fast.

## 3. Environment
Colab (GPU) for indexing; local for the demo.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[COCO 2017 validation images](https://cocodataset.org/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Embed images and captions with CLIP
2. Zero-shot classification on a small labelled set
3. Build a text-to-image search index
4. Gradio demo + evaluate Recall@K on COCO captions

## 6. Testing checklist
- [ ] Embeddings are normalised before cosine similarity
- [ ] Recall@K computed on held-out captions
- [ ] Index rebuild script is repeatable

## 7. Evaluation metrics
Recall@1/5/10 for text-to-image retrieval.

## 8. Expected final output
Search demo with example queries.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Search your own photo library
- Add image-to-image search
