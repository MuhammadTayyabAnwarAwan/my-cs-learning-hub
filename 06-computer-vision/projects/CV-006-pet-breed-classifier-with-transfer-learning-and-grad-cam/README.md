# CV-006 · Pet Breed Classifier with Transfer Learning and Grad-CAM

**Level:** Intermediate · **Prerequisites:** CV-005. · **Related papers:** [P01](../../../09-research-papers/reading-notes/P01.md), [P03](../../../09-research-papers/reading-notes/P03.md)

## 1. What I will learn
Transfer learning, fine-tuning a pretrained ResNet, and explaining predictions with Grad-CAM.

## 2. Tech stack and why
**Python, PyTorch, torchvision, Gradio**: Pretrained ResNet weights from torchvision; Gradio makes a quick demo that can run on Hugging Face Spaces.

## 3. Environment
Google Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[Oxford-IIIT Pet](https://www.robots.ox.ac.uk/~vgg/data/pets/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Fine-tune ResNet-18/50: frozen backbone vs full fine-tuning
2. Compare against CV-005 trained-from-scratch model
3. Implement Grad-CAM heatmaps for correct and wrong predictions
4. Gradio demo deployed to Hugging Face Spaces

## 6. Testing checklist
- [ ] Same preprocessing at training and inference
- [ ] Grad-CAM highlights the animal, not background, on most samples
- [ ] Demo works on new pet photos

## 7. Evaluation metrics
Top-1 and top-5 accuracy over 37 breeds.

## 8. Expected final output
Live demo link + README with Grad-CAM examples.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try a Vision Transformer (ViT) backbone
- Write a short report comparing CNN vs ViT
