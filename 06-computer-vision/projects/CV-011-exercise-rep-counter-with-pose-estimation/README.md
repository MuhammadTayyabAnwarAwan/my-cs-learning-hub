# CV-011 · Exercise Rep Counter with Pose Estimation

**Level:** Intermediate · **Prerequisites:** CV-007; your Basketball Player Similarity project. · **Related papers:** –

## 1. What I will learn
Human pose keypoints, joint-angle calculation, temporal smoothing, state machines for counting.

## 2. Tech stack and why
**Python, MediaPipe Pose, OpenCV, NumPy**: MediaPipe Pose runs in real time on CPU; you already used it in Basketball Player Similarity.

## 3. Environment
Local Windows with webcam.
- Local Windows: `python -m venv .venv` → `.venv\Scripts\activate` → `pip install -r requirements.txt`
- Colab/Kaggle: upload the notebook, enable GPU (Runtime → Change runtime type).

## 4. Dataset
Your own recorded exercise videos (squats, push-ups). Never commit datasets: keep them in `data/` (ignored by Git) and document how to download them.

## 5. Implementation milestones (tick in the schedule; one milestone ≈ one project session)
1. Extract 33 keypoints from webcam frames
2. Compute joint angles and smooth them over time
3. Count reps with a state machine; give form feedback
4. Evaluate against hand-counted videos

## 6. Testing checklist
- [ ] Count matches hand count on 5 videos
- [ ] Works when the person partly leaves the frame
- [ ] FPS reported

## 7. Evaluation metrics
Rep-count accuracy, FPS.

## 8. Expected final output
Demo video + README explaining the angle logic.

## 9. GitHub documentation (portfolio checklist)
- [ ] README: problem, demo GIF/screenshot, results table, how to run
- [ ] `requirements.txt` with pinned versions
- [ ] Clear folder structure: `src/`, `notebooks/`, `tests/`
- [ ] Limitations and future work section
- [ ] Optional: move to its own public repo and pin it on your profile when finished

## 10. Improvements and extensions
- Add more exercises
- Reuse your similarity engine to compare to a coach's form
