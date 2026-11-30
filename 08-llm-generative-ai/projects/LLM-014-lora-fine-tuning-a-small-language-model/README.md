# LLM-014 · LoRA Fine-Tuning a Small Language Model

**Level:** Advanced · **Prerequisites:** NLP-006, LLM-007; read P20 (LoRA). · **Related papers:** [P19](../../../09-research-papers/reading-notes/P19.md), [P21](../../../09-research-papers/reading-notes/P21.md)

## 1. What I will learn
Fine-tuning vs prompting vs RAG, LoRA/PEFT, quantisation, evaluation before and after.

## 2. Tech stack and why
**Python, Hugging Face Transformers, PEFT, Datasets**: PEFT implements LoRA so a small model can be fine-tuned on a free GPU.

## 3. Environment
Google Colab or Kaggle (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
A small instruction dataset you build from your notes (200–500 examples). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Build and clean the instruction dataset
2. Baseline evaluation of the base model
3. LoRA fine-tuning run; log loss
4. Before/after evaluation and model card

## 6. Testing checklist
- [ ] Train/eval split with no duplicates
- [ ] Same prompts for before/after
- [ ] Model card lists limitations

## 7. Evaluation metrics
Task accuracy on held-out examples; training cost/time.

## 8. Expected final output
Fine-tuned adapter on the Hugging Face Hub + report.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Try QLoRA (4-bit) to fit a larger model
