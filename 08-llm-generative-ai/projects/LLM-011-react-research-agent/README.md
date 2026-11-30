# LLM-011 · ReAct Research Agent

**Level:** Advanced · **Prerequisites:** LLM-008, LLM-010; read P18 (ReAct). · **Related papers:** [P17](../../../09-research-papers/reading-notes/P17.md)

## 1. What I will learn
The ReAct pattern (reason + act), agent loops, stopping criteria, cost and safety limits.

## 2. Tech stack and why
**Python, LangGraph (or plain Python first), arXiv API**: Build the loop in plain Python first, then in LangGraph, to really understand agents.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[Live arXiv search results](https://arxiv.org/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Plain-Python ReAct loop with search and read tools
2. Max-steps and budget limits
3. Port to LangGraph
4. Evaluate on 10 literature questions

## 6. Testing checklist
- [ ] Agent always stops within the step limit
- [ ] Cites real arXiv IDs only (verified by the API)
- [ ] Handles API errors

## 7. Evaluation metrics
Success rate, number of steps, fabricated-citation count (target 0).

## 8. Expected final output
Agent that finds and summarises papers for a research question.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Feed results into your paper-tracker.csv
