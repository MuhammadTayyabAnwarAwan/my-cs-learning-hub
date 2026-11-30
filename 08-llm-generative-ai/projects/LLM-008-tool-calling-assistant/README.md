# LLM-008 · Tool-Calling Assistant

**Level:** Intermediate · **Prerequisites:** LLM-002. · **Related papers:** [P18](../../../09-research-papers/reading-notes/P18.md)

## 1. What I will learn
Function/tool calling, JSON schemas, validating tool arguments, safe execution.

## 2. Tech stack and why
**Python, Ollama (a tool-calling capable model) or a cloud API**: Implementing the tool loop yourself shows how agents work underneath.

## 3. Environment
Local.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
None: tools are a calculator, a unit converter, and search over your notes (LLM-005). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Define tools with JSON schemas
2. Tool-call loop: model chooses tool, you run it, return result
3. Argument validation and error handling
4. Test suite of 20 requests

## 6. Testing checklist
- [ ] Invalid arguments rejected safely
- [ ] No arbitrary code execution
- [ ] Correct tool chosen on test requests

## 7. Evaluation metrics
Correct tool selection rate, task success rate.

## 8. Expected final output
Assistant that can calculate, convert and search your notes.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add a web-search tool with rate limiting
