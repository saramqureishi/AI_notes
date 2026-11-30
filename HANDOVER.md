# HANDOVER — AI Study Assistant for CS5707 Artificial Intelligence

> **To the next AI:** read this whole file before you reply to Sara. It explains who she
> is, how she wants to work, what has been done, and what comes next. Follow the workflow
> in Section 4 every week.

---

## 1. Who the student is

- **Name:** Sara. MSc student at **Brunel University London**.
- **Module:** **CS5707 Artificial Intelligence** (module leader Prof. Yongmin Li). The assessment block code is CS5807.
- **Intake:** January intake. She **already completed Machine Learning and Deep Learning** last
  semester, and she **already knows Google Colab / Jupyter**. Don't re-teach ML/DL basics or
  Colab. This module is *classical AI* and leaves out ML/DL on purpose.
- **Framing she asked for:** "You are a teacher with only 100 hours with me. Make me
  functional. No theory without practical use, no generic lists."
- She is often **in class or short on attention**. She relies on the notes being detailed
  enough to replace the lecture.

## 2. How the module is assessed (drives everything)

- **100% = one 2-hour WRITTEN exam**, held in the winter exam period. **There is no graded coursework.**
- Labs are **ungraded practice**, but they build the intuition the exam rewards.
- Learning outcomes:
  - **LO1:** understand key AI concepts and methods.
  - **LO2:** apply them to problems, justify the approach, and critically evaluate it.
- What the exam asks for: problem formulation, **hand-tracing algorithms**, hand calculations
  (fitness, Bayes posteriors, fuzzy min/max), and comparing or evaluating methods. She does **not**
  write whole programs from memory.
- The study guide encourages using AI tools for study, but copy-paste answers won't pass.

## 3. Course schedule

| Week | Topic | Status |
|---|---|---|
| 1 | Introduction | ✅ Done. Low exam value: skip the PDFs, keep 4 definitions |
| 2 | Search (BFS, DFS, UCS, Greedy, A*) | ✅ Notes + labs + quiz |
| 3 | Genetic Algorithms | ✅ Notes + labs + quiz (no lecture PDF, taught via seminar) |
| 4 | Probabilistic Inference (Bayes, Naive Bayes, Bayes nets) | ✅ Notes + labs + quiz |
| 5 | Fuzzy Systems | ⚠️ **Quiz answered only.** Lecture/lab not yet in the repo |
| 6 | Reading week | — |
| 7 | Image Processing | ✅ Detailed notes + 3 labs run and verified. **Quiz not yet pasted** |
| 8 | Natural Language Processing | ⏳ Not started. **No Week 8 files in the repo**; tested in the exams (word vectors, NB sentiment/text classification, LDA) |
| 9 | Large Language Models | ✅ Seminar answers (7 Qs, with references) + quiz answered (20 Qs). ⏳ **Detailed lecture notes and Lab 9 write-up not written** (labs need a Gemini key and gated HF models, so they could not be run) |
| 10 | Generative AI | ⏳ Not started. **No Week 10 files in the repo**; RAG appears in the 2025-26 exam (8 marks) |

Sara uploads new course PDFs and notebooks to **this repo** (`saramqureishi/AI_notes`) each week.
They go in the repo root and are named like `Lecture W5 ...pdf`, `Lab W5 ...pdf`,
`Seminar W5 ...pdf`, plus `.ipynb` notebooks.

## 4. THE WEEKLY WORKFLOW she wants (follow exactly)

When she says "added week N" or shares the repo link:

1. **Check the repo for new files.** The quickest way is
   `https://api.github.com/repos/saramqureishi/AI_notes/git/trees/HEAD?recursive=1`.
2. **Read everything for that week**: the lecture PDF, seminar PDF, lab PDF, and every notebook.
   Extract the full text and **don't skip slides**.
3. **Write VERY DETAILED lecture notes** to `STUDY_NOTES/WeekN_DETAILED_NOTES.md`.
   She has said "don't miss anything" more than once. Use the structure in Section 5.
4. **Do ALL the labs in one go.** Don't walk through them one task at a time; she asked for this
   explicitly. Actually **run** the code, report the **real verified outputs**, and save clean
   runnable scripts to `STUDY_NOTES/weekN/labN_*.py`. Write the "Discussion" lessons
   (what the results prove) because those match exam-style evaluation.
5. **Quiz:** she pastes the official weekly quiz (multiple choice). For each question give the
   **correct option plus a short explanation of why it's right and why the main trap option
   is wrong**. Save it to `STUDY_NOTES/WeekN_QUIZ_with_answers.md` with:
   - a **one-line score key** at the top (e.g. `1-A 2-B 3-C ...`)
   - a **"Most-missed"** line naming the 2–3 trickiest questions
   - questions grouped by sub-topic
   Answer the quiz questions she gives you. **Don't invent your own practice quiz instead.**
   (I did that once for Week 3, she corrected me, and I replaced it with the real one.)
6. Keep every week's notes in the **same format** so they're consistent.

## 5. Notes format and style (match the existing files)

Use these sections, in this order:
- `## 0. The big idea`: why this topic exists, in plain words.
- Numbered sections for each concept, with **formulas in code blocks** and **tables** for comparisons.
- A **"WORKED EXAMPLE"** section that does the seminar or lecture example **by hand, step by step**.
  This is the most valuable part for a written exam.
- A **"THE LABS (all run & verified)"** section with encoding/formulation, parameters, the real
  results, and the lesson.
- **"Exam-style checklist"** using `- [ ]` items.
- **"Seminar questions (practise)"** with short answer outlines.

Style rules:
- Direct and practical. Mark what is high exam value and what can be ignored.
- **Be honest about gaps.** Say "no lecture PDF this week" or "not verified" rather than guessing.
- Use markdown tables and ASCII. Short paragraphs.
- When something earns marks in a "critically evaluate" question, say so.

## 6. Key content already covered (so you can stay consistent)

- **Week 2 Search:** 4-part formulation (state/action/goal test/path cost). On the 6-city route 1→5,
  UCS gives 1-3-6-5 at cost **20**, and BFS/DFS give 1-6-5 at cost 23. A*: f=g+h. Admissible =
  never overestimates. Consistent ⇒ admissible. On the 8-puzzle, A*(h2 Manhattan) solves
  depth 26 and A*(h1 misplaced) stalls; DFS blows up.
- **Week 3 GA:** design = encoding, fitness, selection, crossover, mutation. The seminar Q1
  bitstring trace: total fitness goes 48 → 81. TSP hit the optimum of 2085. 8-Queens reached
  0 clashes. Map colouring had 1 conflict with pop=10 and 0 with pop=100. This shows GAs are
  not guaranteed to find the optimum.
- **Week 4 Inference:** Bayes rule, marginalisation, Naive Bayes (conditional independence),
  Bayes nets (DAG + CPTs, joint = product). Lecture example: H2 eliminated because p(E2|H2)=0.
  Expert consistency check: Bayes gives 0.18 against the expert's 0.70. Iris NB accuracy is
  about 97% and diabetes about 68%. Monty Hall: stick 1/3 vs switch 2/3, and with 4 doors
  1/4 vs 3/8.
- **Week 7 Image processing:** Haar/Viola-Jones = Haar features + integral image (any rectangle in 4 look-ups) + AdaBoost
  (about 180,000 candidate features in a 24x24 window) + attentional cascade (paper: 38 stages, 6,061 features, about 10 evaluated per window;
  the OpenCV file has 25 stages and 2,913 features). AlexNet 2012: top-5 error 15.3% vs 26.2%. YOLO original: 7x7x(2x5+20) = 7x7x30 tensor.
  Lab results: Haar missed profile and 30-degree tilt; YOLOv3-tiny missed most objects that full YOLOv3 found; Otsu split 24 coins into 96 pieces.
- **Week 9 LLMs:** Transformer = attention only (O(1) sequential steps vs RNN O(n)); logit lens stages = argument formation,
  function application (FFN update, about 2/3 depth), saturation; LoRA W = W0 + BA with W0 frozen (10,000x fewer trainable parameters, 3x less memory on GPT-3);
  RLHF = reward model trained on human *choices* + PPO with a KL penalty. Quiz key: 1-B 2-B 3-C 4-C 5-C 6-C 7-A 8-B 9-C 10-B 11-C 12-B 13-D 14-B 15-B 16-C 17-C 18-B 19-B 20-C.
- **Week 5 Fuzzy (quiz only):** NOT = 1−A, AND = min, OR = max, "very" = A².
  Mamdani steps: fuzzification → rule evaluation (clipping) → aggregation → defuzzification (COG).

## 7. Environment and technical gotchas (sandbox-specific)

- Week 7: OpenCV must be **4.10.x** (`CascadeClassifier` is gone in 5.0); use `opencv-python-headless` (no libGL). Big model files live outside git in `$MODELS`.
- `/root/.local` is **read-only** in the sandbox, so `pip install` fails there. Create a
  workspace venv (`python3 -m venv /projects/sandbox/venv`) and install into it.
- Packages used: `pymupdf` (PDF text extraction), `simpleai` (Week 2 search), `deap` (Week 3 GA),
  `scikit-learn` + `pgmpy` (Week 4), plus `numpy`, `matplotlib`.
- pgmpy now calls the class `DiscreteBayesianNetwork`. The lab PDF uses the old `BayesianNetwork`.
- When the 8-puzzle uses weak heuristics or DFS, it can hang. Run each algorithm with a timeout
  (`timeout 20 ...`); the blow-up itself is a lesson worth noting.
- The sandbox can reset between sessions (venv, `/tmp` and downloaded models disappear). Everything that matters is committed here.
- **Check `git status` and `git fsck` early.** In the Nov 2026 session the first clone's `.git` became damaged (refs pointing at missing objects, tracked PDFs missing).
  Do not repair it in place: make a fresh clone next to it (`git clone ... AI_notes_fresh`).
- The read tool may not see `/tmp`; extract PDF text into the workspace instead.
- Model weights for Week 7 (`yolov3.weights` 248 MB, `yolov3-tiny.weights`, `yolov8m-seg.pt`) are **not in git**; download links are in `Week7_DETAILED_NOTES.md` section 10.
- **Git policy:** never commit to `main`; use a branch and a PR (`gh api repos/.../pulls`; `gh pr create` does not work here).
- Sara reads in a **browser** with no local filesystem. Show key results in chat, and
  push notes to GitHub so she can read them.

## 8. Other modules (keep them separate)

- Sara also takes **CS5702 Modern Data** (R / RMarkdown, Prof. Martin Shepperd). Its materials
  are in a **different repo**: `saramqureishi/modern_data`. Assessment is shared with CS5701
  through CS5801 (coursework) and CS5802 (2-hour closed-book exam).
  I started reading its Week 3 ("Engineering or Hacking?") but **did not finish the notes or labs**.
  If she asks about it, **keep those notes in that repo**, not mixed into AI_notes.
- **Always confirm which module/repo** a "Week N" request refers to before writing notes.

## 9. Pending / next steps (updated 26 Nov 2026)

**Exam context first:** the two past papers (`CS5807 Examination Paper 2024-25.pdf`, `2025-26.pdf`) are analysed in
`STUDY_NOTES/EXAM_PAPERS_ANALYSIS.md`. Four hand-worked questions repeat every year (search trace, GA design, two-evidence Bayes,
fuzzy centre-of-gravity), plus one language and one vision "describe a method" question. Sara has **not started revising**, so prioritise practice over more notes.

1. **Week 5 Fuzzy Systems (highest priority).** Sara's Adobe upload appears to contain the fuzzy lecture, lab (tipping, project risk, washing machine) and exercises,
   but **they are not in this repo**. Ask her to upload them here. Then write `Week5_DETAILED_NOTES.md` and run the labs (`scikit-fuzzy`).
   The fuzzy exam answers are already worked in `EXAM_PAPERS_ANALYSIS.md` section 6 (73.57 and 22.82).
2. **Forward/backward chaining:** tested in 2024-25 Q3 (16 marks) but absent from the notes. A worked solution is in `EXAM_PAPERS_ANALYSIS.md` 6.5.
   Ask which lecture/reading covers it and add a short note.
3. **Solve the search maps** (2024-25 Q1, 2025-26 Q1): render the PDF pages to images and read the edge costs; 2024-25 Q1 looks like the Lab 2 route graph (verify).
4. **Week 8 NLP and Week 10 Generative AI/RAG:** when the files arrive, same workflow (detailed notes, labs, quiz). Needed for 2024-25 Q6 and 2025-26 items 12, 15, 16, 19 and Q5.
5. **Week 7 quiz** when Sara pastes it; **Week 9 detailed notes** (lecture history: N-gram to Transformer, model sizes, unified multi-task models, instruction fine-tuning, Llama) and Lab 9 write-up.
6. Practice-exam mode: Sara answers, the AI marks her answers (hand traces of UCS/A*, GA bitstring, Bayes posteriors, fuzzy COG).
7. Suggested questions for the lecturer before the revision class (see section 11).

## 10. File map

```
HANDOVER.md                      <- this file
STUDY_NOTES/
  README.md                      <- index of all notes
  00_How_Assessed.md
  01_Week1_Introduction.md
  02_Week2_Search.md             (short version)
  03_Week2_Lab_Results.md
  Week2_DETAILED_NOTES.md  + Week2_QUIZ_with_answers.md
  Week3_DETAILED_NOTES.md  + Week3_QUIZ_with_answers.md
  Week4_DETAILED_NOTES.md  + Week4_QUIZ_with_answers.md
  Week5_QUIZ_with_answers.md
  Week7_DETAILED_NOTES.md
  Week9_SEMINAR_ANSWERS.md  + Week9_QUIZ_with_answers.md
  EXAM_PAPERS_ANALYSIS.md        <- both past papers, patterns, worked answers
  ADOBE_STUDY_SPACE_REVIEW.md    <- side task: testing Adobe's tool (optional)
  week1/ week2/ week3/ week4/ week7/    <- runnable verified lab scripts
```

## 11. Session log and state (12-26 Nov 2026)

**Done this session**
- Week 7: detailed notes + three verified labs (PR #2). Week 9: seminar answers with references + quiz (PR #3).
- Read both past exam papers; wrote `EXAM_PAPERS_ANALYSIS.md` with verified worked answers.
- Side task: Sara tested Adobe's "Study Space" with about 50 uploaded files. Findings, better prompts and a draft of her feedback are in `ADOBE_STUDY_SPACE_REVIEW.md`.
  Mention it only if she asks.

**Git state:** work was consolidated on branch `session-handover` (merges the week7 and week9 branches plus these docs). **Sara needs to merge that PR on GitHub**
(then PRs #2 and #3 can be closed). Until then `main` does not contain any of this session's work.

**How Sara works (observed)**
- She reads in a browser and is often short of time. Put the answer in chat, not only in files, and keep the first reply short.
- When she says "I don't get it" she wants plain language (what the algorithm *actually does*), not more detail. When she says "more detailed" she wants worked steps.
- She asks for **sources** for answers: cite lecture slide numbers and paper page numbers, and say what is your own calculation or judgement.
- Say plainly what could not be run or checked (e.g. the Week 9 labs).

**Questions worth asking the lecturer (not answered in any file)**
1. Is the exam open-material with laptops again (2024-25 allowed it), and are calculators allowed? 2. Do the multiple-choice items have equal marks, any negative marking?
3. Will the pattern repeat (search, GA, Bayes, fuzzy + language and vision "describe" questions)? 4. Is forward/backward chaining examinable and where was it taught?
5. Which Week 8 and 10 topics are examinable, is RAG? 6. Can one past question (ideally fuzzy) be worked on the board?
