# NLP-008 · News Summarizer: Extractive vs Abstractive

**Level:** Advanced · **Prerequisites:** NLP-006. · **Related papers:** –

## 1. What I will learn
Extractive summarisation (TextRank), abstractive summarisation with pretrained seq2seq models, ROUGE.

## 2. Tech stack and why
**Python, Hugging Face Transformers, Evaluate (ROUGE), networkx**: Comparing a graph-based method and a pretrained model shows the trade-offs clearly.

## 3. Environment
Colab (GPU).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[CNN/DailyMail (Hugging Face)](https://huggingface.co/datasets/abisee/cnn_dailymail). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Implement TextRank extractive summaries
2. Run a pretrained abstractive model (BART/T5)
3. Compute ROUGE on 200 test articles
4. Human check: factual errors in 20 summaries

## 6. Testing checklist
- [ ] Same test articles for both methods
- [ ] ROUGE computed with a standard library
- [ ] Long articles truncated consistently

## 7. Evaluation metrics
ROUGE-1, ROUGE-2, ROUGE-L; manual factuality check.

## 8. Expected final output
Comparison report + demo.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Compare with an LLM summary from LLM-003
