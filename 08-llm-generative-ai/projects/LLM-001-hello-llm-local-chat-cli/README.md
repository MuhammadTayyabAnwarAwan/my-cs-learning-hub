# LLM-001 · Hello LLM: Local Chat CLI

**Level:** Beginner · **Prerequisites:** Python basics, HTTP requests. · **Related papers:** –

## 1. What I will learn
How LLM chat APIs work: messages, roles, temperature, tokens, streaming; running an open model locally.

## 2. Tech stack and why
**Python (standard library), Ollama**: Ollama runs open models locally for free, so you learn the API without paying or exposing keys.

## 3. Environment
Local Windows (8 GB RAM is enough for a small model).
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
None: you chat with the model. Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Install Ollama, pull a small model, call it from Python
2. Chat loop with history and a system prompt
3. Streaming output and temperature experiments (log results)
4. Count tokens/time per answer; README with findings

## 6. Testing checklist
- [ ] Handles the model server being off with a clear message
- [ ] History grows and can be reset
- [ ] No secrets in the repo

## 7. Evaluation metrics
Latency and tokens per second for two model sizes.

## 8. Expected final output
Working CLI + notes on how sampling settings change answers.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add an optional cloud API backend using environment variables
