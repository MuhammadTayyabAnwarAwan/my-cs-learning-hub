# LLM-002 · Prompt Engineering Playground

**Level:** Beginner · **Prerequisites:** LLM-001. · **Related papers:** [P14](../../../09-research-papers/reading-notes/P14.md)

## 1. What I will learn
Zero-shot, few-shot, chain-of-thought, structured JSON output, prompt testing.

## 2. Tech stack and why
**Python, Streamlit, Ollama**: A small web UI makes it easy to compare prompts side by side and save experiments.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
20 hand-written test tasks (maths, classification, extraction). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. UI to run one task with several prompt styles
2. Save every run (prompt, output, settings) to a CSV
3. Score outputs on your 20 tasks
4. Write a prompt-pattern cheat sheet from your results

## 6. Testing checklist
- [ ] Experiments are reproducible (fixed settings logged)
- [ ] JSON outputs validated
- [ ] UI handles model errors

## 7. Evaluation metrics
Task accuracy per prompt style.

## 8. Expected final output
Playground app + evidence-based prompt cheat sheet.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add automatic scoring with a second model
