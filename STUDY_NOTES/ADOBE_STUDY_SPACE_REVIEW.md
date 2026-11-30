# Adobe Study Space — test notes (side task, optional)

> Context: Sara uploaded about 50 course files to Adobe's "Study Space" to test it and write feedback for a programme that asked
> *"What helped you study, and what would you change? Be specific and honest."* This is **not** part of the CS5707 weekly workflow.
> I (the AI) never saw her 50 files or the tool; everything below comes from the text she pasted from the tool and from checking it against the repo PDFs.
> Where I describe how the tool works internally, that is **inference from its behaviour**, not something the tool says.

## 1. What the tool produced (summary of three rounds)

**Round 1: the revision guide** (one prompt, six topics: search, GA, Bayes, fuzzy, image processing, NLP).
Failures against her own instructions:
- Cited internal IDs (`doc_urn:aaid:sc:AP:...`) instead of file names or slide numbers.
- Worked examples were not "every step": BFS ended with "and so on", GA with "repeat steps", the fuzzy example had no membership values and an unverifiable "35%" answer.
- "Exam question types" were generic and ignored the real papers (no year, marks or question numbers).
- Practice answers were not mark schemes (e.g. "diagram provided", "full answer requires diagram"); it never said "not in my files".
- Factual errors: said Naive Bayes gives a product of **marginals** (should be conditionals P(Ei|H)); said to use logs to avoid **overflow** (it is **underflow**); said neural nets beat traditional detectors in "accuracy **and speed**" (Haar is among the fastest); the fuzzy mistakes list confused rule evaluation (min for AND, **max for OR**) with aggregation (max over clipped outputs). The Bayes example's 0.34/0.34/0.32 truncates 0.3451 (exact: 0.338, 0.345, 0.317).
- Missing topics: forward/backward chaining (16 marks in 2024-25), LLMs/Transformer/LoRA/RLHF/prompting, RAG, generative AI.

**Round 2: "what can you see?"** It accepted the rules, said it cannot see file names, and listed some materials as "non-exhaustive".
It reported seeing the 2025-26 paper only as MCQ items 1-13 and written Q1-4, and the 2024-25 paper only as the cover and Q1-4 (Q4 cut after the priors).
It described the Fuzzy lecture as visible only up to an early slide ("Characteristic Function of a Crisp Set"), and claimed the LLM lecture ends with a reference list (Ba, Bahdanau, Vaswani...) which does **not** match the repo's Week 9 lecture (that ends with a Summary slide 55).

**Round 3: verbatim quote tests** (graded against the real PDFs):
| Test | Result |
|---|---|
| 2024-25 Q4 (disease) | Correct |
| 2024-25 Q5 (rainfall) rules | Dropped a word ("THEN is low"; real: "THEN rainfall_chance is low") |
| 2024-25 Q5 fuzzy sets | **Every set had 10 values; the real sets have 11 (the value at x=100 is missing from each).** Solving with these gives COG 67.8 instead of the correct **73.57** |
| 2024-25 Q5 instructions | Missing: "Evaluate ... x=70% and y=40% ... AND min, OR max, clipping, centre of gravity ... (16 marks)". It did say the question text "stops here" |
| 2024-25 Q6, Q7 | Reported "not visible" (honest, but they exist) |
| 2025-26 items 13-20 | Stems and first three options correct; **the 4th option of every item was cut mid-sentence** (e.g. "...increasing the GPU memory", real: "...requirement."), yet it said "none are missing" |
| 2025-26 Q5, Q6 | Quoted correctly (8 marks each); did not mention that Q6 refers to a figure |
| "List the slide titles of the Fuzzy lecture" | **"NOT IN MY FILES"**, contradicting Round 2 where it listed that lecture. Partly caused by the prompt rule "write NOT IN MY FILES and stop" |

**Conclusions:** it follows format rules and is honest about some gaps, but (a) it does not read whole files (it behaves as if it answers from retrieved fragments), (b) it does not notice its own truncation or missing table values, and (c) its answers about the same file can differ between queries.

## 2. Improved prompts

**Step 1: rules (send once)**
```
RULES for everything you write in this shared space:
1. Use ONLY my uploaded files. Do not use outside knowledge.
2. Cite every point as [document title as it appears at the top of the text, slide or page number].
   Never cite internal IDs. If no slide/page number is visible, write "no page visible".
3. Quote definitions and formulas verbatim, in quotation marks, with the slide number.
4. If part of something is visible, give that part and say exactly what is missing.
   Write "NOT IN MY FILES" only if nothing at all is visible.
5. Mark every sentence that is your own explanation as [ADDED], not cited.
6. Show every calculation step with numbers. No "and so on", no "repeat".
7. Practice answers must be marking-scheme style: list each mark point and its marks.
8. At the end of each answer, list every document you used.
9. When you quote a multiple-choice item, state how many options you can see and whether each
   ends with a full stop. If an option stops mid-sentence, write "[CUT OFF]".
10. When you quote a fuzzy set, count the values. Each set must have 11 values (for 0, 10, ..., 100).
    If it has fewer, write "[VALUE MISSING]". Never invent a value.
Reply "understood".
```

**Step 2: coverage check**
```
Before writing anything, check what you can actually see.
1. For each exam paper: the year if visible, the number of multiple-choice items, the number of written
   questions, and the first line of each written question. Say which items or questions are missing.
2. For each lecture, lab and seminar: its title, and the first and last slide or page you can see.
3. List topics from this set with NO lecture slides visible: search, genetic algorithms, Bayesian reasoning,
   fuzzy systems, image processing, NLP, large language models, rule-based expert systems (forward and backward chaining).
```

**Step 3: retrieval by distinctive phrase** (works better than "Question 5")
```
Find the text that begins "Evaluate the rainfall_chance with humidity x=70%". Quote the whole paragraph,
including the operations list, the four numbered steps, and the marks.
```
```
Find the text that begins "Assume you have a large collection of texts from various categories". Quote the whole
question, and the one after it that begins "Face detection is the process".
```

**Step 4: one topic per message** (template, fuzzy shown; change the topic and part C each time)
```
Topic: FUZZY SYSTEMS. Use only the lecture, lab, seminar and exam-paper files about fuzzy.
A. EXAM QUESTIONS: list each fuzzy question in my exam papers: year, question number, marks, exact task wording.
B. DEFINITIONS AND FORMULAS: fuzzy set, membership, complement, AND, OR, linguistic variable, hedges, Mamdani steps,
   centre of gravity. Quote each verbatim.
C. WORKED EXAMPLE: take the fuzzy exam question with x=70 and y=40. Show (1) each membership value read off,
   (2) each rule strength with min or max, (3) each clipped set, (4) the aggregated set at every z from 0 to 100,
   (5) the centre-of-gravity numerator and denominator, (6) the final answer.
D. PRACTICE: 3 exam-style questions with mark-by-mark answers, using different numbers from the worked example.
E. COMMON MISTAKES: only those visible in my files (seminar, quiz, answers). Anything else tagged [ADDED].
F. GAPS: list everything you could not find.
```

**Ground-truth block to paste into prompts** (so section "exam question types" cannot be invented):
```
EXAM FACTS (use exactly; do not change):
CS5807 2024-25, 7 questions, answer all, 2 hours: Q1 search (BFS, DFS, UCS, A*) 16 marks; Q2 GA design 16;
Q3 forward and backward chaining 16; Q4 Bayes with two symptoms 16; Q5 fuzzy rainfall, x=70 and y=40, 16;
Q6 design a text classifier 10; Q7 describe face detection 10.
CS5807 2025-26: Section I has 20 multiple-choice items; Section II is 60 marks: Q1 search 12, Q2 GA 10,
Q3 Bayes 12, Q4 fuzzy 10, Q5 design a RAG system 8, Q6 describe object detection 8.
```

## 3. Test cases with known answers (see `EXAM_PAPERS_ANALYSIS.md` section 6 for the working)
| Test | Correct answer |
|---|---|
| 2024-25 Q5 rainfall, x=70, y=40 | Rule strengths 0.5 / 0.2 / 0; COG = 206 / 2.8 = **73.57** |
| 2025-26 Q4 risk, x=70, y=40 | Rule strengths 0.8 / 0.2 / 0; COG = 89 / 3.9 = **22.82** |
| 2024-25 Q4 disease | After S1: 0.333 / 0.667. After S1 and S2: **0.636 / 0.364** |
| 2025-26 Q3 intruder | After E1: 0.321 / 0.679. After E2: 0.457 / 0.543. After both: **0.883 / 0.117** |
| 2024-25 Q3 chaining | Forward: F→A, A&E→B, B&C→D. Backward: D needs B,C; B needs A,E; A needs F |

## 4. Review checklist (score the tool 0/1 on each)
1. Every point has a real document title and slide/page.  2. Definitions are verbatim quotes.  3. Worked examples end in the correct numbers above.
4. Exam question types name year, number and marks.  5. It writes "not in my files" (or a partial-visibility note) instead of guessing.
6. No factual errors (see section 1 list).  7. Practice answers are mark schemes.  8. All six topics plus chaining and LLMs covered.
**Round 1 scored:** all eight checklist items fail. In Round 3 it passed on honesty about cut-off Q5 and missing Q6/Q7 but failed on counting its own data.

## 5. Draft feedback Sara can submit (her voice; adjust freely)
> **What worked:** Once I gave Study Space explicit rules (use only my files, tag anything it added, say when something isn't visible), it followed them. It labelled its own explanations as added, and it told me when text was cut off. For example, it said Questions 6 and 7 of my 2024-25 exam paper weren't visible rather than inventing them. That honesty is what made it possible to check its work.
>
> **What got in my way:** It can't tell how much of my files it has actually read. I asked it to quote every question in two exam papers and it returned only parts. It cut off the last option of every multiple-choice item, then said "none are missing". Every fuzzy-set table lost its final value, so using its numbers gives a centre of gravity of about 67.8 instead of the correct 73.57. When I asked about the same lecture twice, it listed it once and said "NOT IN MY FILES" the next time. Its citations were internal IDs rather than file names or slide numbers, so I couldn't look anything up.
>
> **What I'd build next:** A coverage report for each answer ("read pages 1-3 of 4 of this file"). Citations that open the exact slide. A self-check that counts things before claiming completeness, such as options per question or values per table. For a study tool where one number can be wrong, those checks matter more than longer answers.
