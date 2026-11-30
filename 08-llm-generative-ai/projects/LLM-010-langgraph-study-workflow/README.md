# LLM-010 · LangGraph Study Workflow

**Level:** Advanced · **Prerequisites:** LLM-009. · **Related papers:** –

## 1. What I will learn
Stateful graphs, nodes and edges, conditional routing, human-in-the-loop checkpoints.

## 2. Tech stack and why
**Python, LangGraph, Ollama**: LangGraph is designed for multi-step, stateful LLM workflows (you list it on your CV, so build one).

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your notes and paper collection. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Design the graph: plan, retrieve, draft, self-check, revise
2. Implement nodes and state
3. Add a human approval step
4. Trace and log every run

## 6. Testing checklist
- [ ] Graph terminates on every test input
- [ ] Self-check catches at least some unsupported claims
- [ ] Logs show each node's output

## 7. Evaluation metrics
Task success rate on 15 study questions; average steps per run.

## 8. Expected final output
Workflow that writes revision notes for any topic in your hub.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Generate quiz questions from your notes
