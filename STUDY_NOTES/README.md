# CS5707 Artificial Intelligence — Study Notes Index

Assessment: **100% two-hour written exam.** See `00_How_Assessed.md`.
If you're an AI assistant picking this up, read `../HANDOVER.md` first.

| Week | Topic | Detailed notes | Quiz (answers) | Labs |
|---|---|---|---|---|
| 1 | Introduction | `01_Week1_Introduction.md` | — | `week1/` |
| 2 | Search | `Week2_DETAILED_NOTES.md` (+ `02_Week2_Search.md`, `03_Week2_Lab_Results.md`) | `Week2_QUIZ_with_answers.md` | `week2/` |
| 3 | Genetic Algorithms | `Week3_DETAILED_NOTES.md` | `Week3_QUIZ_with_answers.md` | `week3/` |
| 4 | Probabilistic Inference | `Week4_DETAILED_NOTES.md` | `Week4_QUIZ_with_answers.md` | `week4/` |
| 5 | Fuzzy Systems | *pending (lecture not yet uploaded)* | `Week5_QUIZ_with_answers.md` | — |
| 7 | Image Processing (Haar, YOLO, segmentation) | `Week7_DETAILED_NOTES.md` | *pending (quiz not yet pasted)* | `week7/` |
| 8 | Natural Language Processing | *no files in repo yet* | — | — |
| 9 | Large Language Models | `Week9_SEMINAR_ANSWERS.md` (seminar, with references); lecture notes pending | `Week9_QUIZ_with_answers.md` | not run (needs Gemini key and gated models) |
| 10 | Generative AI | *no files in repo yet* | — | — |
| — | **Past exam papers** | `EXAM_PAPERS_ANALYSIS.md` | — | — |
| — | **GA exam notes + all Seminar W3 and past-paper answers** | `GA_EXAM_NOTES.md` / `GA_EXAM_NOTES.docx` | — | `tools/md_to_docx.py` |
| — | **Search exam notes + worked seminar and past-paper answers** | `SEARCH_EXAM_NOTES.md` | — | `week2/verify_search_traces.py` |
| — | Adobe Study Space test (side task) | `ADOBE_STUDY_SPACE_REVIEW.md` | — | — |

## Running the lab scripts
```
python3 -m venv venv && . venv/bin/activate
pip install simpleai deap scikit-learn pgmpy numpy matplotlib
python week2/lab2_route.py
python week3/lab3_tsp.py
python week4/lab4_montyhall.py
# week 7 needs MODELS=<folder with model files>, see Week7_DETAILED_NOTES.md section 10
python week7/lab7_1_face_haar.py
```
