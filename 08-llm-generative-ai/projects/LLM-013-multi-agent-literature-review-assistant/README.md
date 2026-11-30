# LLM-013 · Multi-Agent Literature Review Assistant

**Level:** Advanced · **Prerequisites:** LLM-011, LLM-007. · **Related papers:** [P17](../../../09-research-papers/reading-notes/P17.md), [P11](../../../09-research-papers/reading-notes/P11.md)

## 1. What I will learn
Multi-agent design (searcher, reader, critic), evaluation of agent outputs, deployment and monitoring.

## 2. Tech stack and why
**Python, LangGraph, FastAPI, Docker**: Combines everything from the track into one deployable system.

## 3. Environment
Local; deploy the API to a free tier service.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
[arXiv API + your paper collection](https://arxiv.org/). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Design agent roles and message flow
2. Implement and test each agent separately
3. Combine into one workflow with a critic step
4. Deploy with logging and a simple dashboard

## 6. Testing checklist
- [ ] No invented papers (every ID verified)
- [ ] Critic rejects unsupported claims in test cases
- [ ] Deployment health check

## 7. Evaluation metrics
Citation accuracy, review quality (rubric), latency, cost per run.

## 8. Expected final output
Tool that drafts a literature review: directly useful for your research.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Export to BibTeX for Zotero
