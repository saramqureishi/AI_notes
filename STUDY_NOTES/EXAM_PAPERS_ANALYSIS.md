# CS5807 Past Exam Papers — Analysis, Patterns and Worked Answers

> Sources (repo root): `CS5807 Examination Paper 2024-25.pdf` (4 pp.) and `CS5807 Examination Paper 2025-26.pdf` (8 pp.).
> I read both by text extraction. **The figures (maps, graphs, the face/horse images) were NOT read**, so the search questions are not solved here.
> Everything marked "verified" was calculated in Python from the numbers printed in the papers. The multiple-choice answers in section 5 are my own judgement from the course content, **not an official key**.

---

## 1. Format

| | 2024-25 (January, Full) | 2025-26 |
|---|---|---|
| Cover sheet | Yes: CS5807, 2 hours, 7 questions, **answer all** | **None in the PDF** (starts at the multiple-choice items) |
| Permitted materials | "All materials available at the module webpages" (Brightspace); stationery lists "Pen, blank papers, laptops". The **calculators** line was left as "Yes / No". | Unknown: **ask the lecturer whether it is open-material again** |
| Section I | none | 20 multiple-choice items (marks per item **not stated**; if the paper totals 100, Section I would be 40, i.e. 2 each. This is an inference) |
| Section II | 7 written questions = 100 marks (16×5 + 10×2) | 6 written questions = **60 marks** (12+10+12+10+8+8) |

## 2. The questions

### 2024-25 (all compulsory)
| Q | Topic | Marks | Task |
|---|---|---|---|
| 1 | Search | 16 | 6 cities (figure), start City 1, goal City 5. Show node expansion and the path for BFS (alphabetic queue), DFS (alphabetic), UCS, A* with the straight-line distances 1:18, 2:12, 3:5, 4:6, 5:0, 6:9 |
| 2 | Genetic algorithm | 16 | Robot visits N workstations once, minimise total move time: design a GA |
| 3 | Rule-based expert system | 16 | Rules: 1: B&C→D; 2: A&E→B; 3: F→A; 4: G→H; 5: H&I→J. Facts F, E, G, C, I. Infer D by forward and by backward chaining |
| 4 | Bayes | 16 | p(C1)=0.2, p(C2)=0.8; p(S1\|C1)=0.6, p(S1\|C2)=0.3; p(S2\|C1)=0.7, p(S2\|C2)=0.2; S1, S2 independent. (1) posteriors after S1; (2) after S1 and S2 |
| 5 | Fuzzy | 16 | Rainfall; x=humidity=70%, y=cloud_cover=40%; AND=min, OR=max, clipping, centre of gravity; show fuzzification, rule evaluation, aggregation, defuzzification |
| 6 | Text classification | 10 | "Design a solution to perform classification from any new texts" into categories such as business, weather, sports, science |
| 7 | Face detection | 10 | "Describe a method to perform this task" (figure) |

### 2025-26
**Section I (20 multiple-choice items)** by topic: search 3 (items 1–3), genetic algorithms 3 (4–6), Bayes 2 (7–8), fuzzy 2 (9–10), YOLO (11), word vectors (12), LoRA (13), Haar (14), LDA (15), Naive Bayes sentiment (16), RLHF (17), system vs user prompt (18), generative AI (19), instance vs semantic segmentation (20).

**Section II (60 marks)**
| Q | Topic | Marks | Task |
|---|---|---|---|
| 1 | Search | 12 | Romania map (figure), start Sibiu, goal Bucharest; BFS, DFS (alphabetic), UCS, A*. Straight-line distances printed: Bucharest 0, Fagaras 178, Pitesti 98, Rimnicu Vilcea 193, Sibiu 253 |
| 2 | Genetic algorithm | 10 | Warehouse picker route, minimise distance: specify (1) encoding, (2) fitness function, (3) generic operations |
| 3 | Bayes | 12 | p(H1)=0.05, p(H2)=0.95; p(E1\|H1)=0.90, p(E1\|H2)=0.10; p(E2\|H1)=0.80, p(E2\|H2)=0.05. (1) after E1, (2) after E2, (3) after both |
| 4 | Fuzzy | 10 | Project risk (funding x, staffing y), x=70%, y=40%; same four steps as above |
| 5 | RAG | 8 | Describe how you would design a Retrieval-Augmented Generation system to query information on proprietary products for a company |
| 6 | Object detection | 8 | "Describe a method" to find and locate a target object (horse, person, dog) in an image (figure) |

## 3. Patterns (what repeats)
1. **Four hand-worked/design questions appear every year:** search trace, GA design, two-evidence Bayes, fuzzy inference with centre of gravity. They are 64 of 100 marks (2024-25) and 44 of the 60 written marks (2025-26).
2. **One language question and one vision question** ("design/describe a method"): text classification + face detection (2024-25); RAG + object detection (2025-26).
3. **The membership functions are identical in both papers** (same numbers, renamed: low/moderate/high = inadequate/marginal/adequate, partial = small, dense = large, and the output sets C1–C3 are identical). **The rules and which output set each rule uses differ, so the answers differ** (73.57 vs 22.82), but the method is the same.
4. **The questions mirror the seminars:** Week 7 Q2 (Haar cascade) ~ 2024-25 Q7; Week 7 Q4 (semantic vs instance) ~ item 20; Week 7 Q5 ~ 2025-26 Q6; Week 9 Q4 (LoRA) ~ item 13; Week 9 Q5 (RLHF) ~ item 17; Week 9 Q3 (prompts) ~ item 18. The Week 9 quiz repeats items 13, 17 and 18's ideas almost word for word.
5. 2024-25 Q1 uses a **6-city graph with start 1 and goal 5**, which looks like the same route problem as **Lab 2** (the notes record UCS = 1-3-6-5 at cost 20, BFS/DFS = 1-6-5 at cost 23). **Not verified: view the figure in the PDF to confirm.**

## 4. Gaps in the notes (as of this commit)
| Gap | Where it is tested |
|---|---|
| **Forward/backward chaining** (not in any note or lecture I could find; probably taught elsewhere or in Negnevitsky ch. 2) | 2024-25 Q3, 16 marks. A worked solution is in section 6.5 below |
| **Week 5 fuzzy lecture, lab and exercises** (not in the repo; Sara's Adobe upload appears to contain them) | Every year, 10-16 marks |
| **Week 8 NLP** (word vectors, Naive Bayes sentiment/text classification, LDA) | 2024-25 Q6; 2025-26 items 12, 15, 16 |
| **Week 10 Generative AI and RAG** | 2025-26 item 19, Q5 |
| Week 3 GA lecture slides (Sara's Adobe upload seems to have them; repo does not) | GA design every year |

## 5. 2025-26 multiple-choice: my answers (by option text; not an official key)
1. BFS is cost-optimal when **all action costs are identical**. 2. DFS advantage: **much lower memory**. 3. A* needs an **admissible** heuristic (never overestimates). 4. Fitness function: **quantitatively evaluates** how good a solution is. 5. Mutation: **introduces/maintains diversity**, avoiding premature convergence. 6. GAs for NP-hard problems because **the search space grows exponentially**, making exhaustive search infeasible. 7. Naive: **all features conditionally independent given the class**. 8. Prior = belief **before** evidence; posterior = **after**. 9. Linguistic variable: **values are words/sentences**, not numbers. 10. Defuzzification: **aggregate fuzzy set → one crisp number**. 11. YOLO: **single regression problem, one pass**. 12. Word vectors **capture semantic and syntactic relationships**. 13. LoRA: **freeze the weights and inject trainable rank-decomposition matrices**. 14. Haar: **one of the fastest detectors**, suitable for real time. 15. LDA: **a document is a mixture of hidden topics; a topic is a collection of words**. 16. NB sentiment: **multiply the probabilities of the word features, assuming independence**. 17. RLHF trained on human-ranked data: **the Reward Model**. 18. **System prompt sets the rules/persona; user prompt is the query.** 19. Generative AI: **creates novel, realistic data instances**. 20. **Instance segmentation separates objects of the same class; semantic does not.**

## 6. Worked answers (verified)

### 6.1 2024-25 Q5: rainfall, x = 70, y = 40
Read the sets at the grid points x = 70 and y = 40 (z-axis 0, 10, ..., 100; **each set has 11 values**):
```
 humidity 70:  low A1 = 0.0   moderate A2 = 0.2   high A3 = 0.5
 cloud 40:     partial B1 = 0.8   dense B2 = 0.2
```
**Rule evaluation** (AND = min, OR = max):
```
 R1: high OR dense        = max(0.5, 0.2) = 0.5  -> rainfall HIGH   clipped at 0.5
 R2: moderate AND partial = min(0.2, 0.8) = 0.2  -> rainfall MEDIUM clipped at 0.2
 R3: low                  = 0.0                  -> rainfall LOW    clipped at 0.0
```
**Aggregation** (max of the clipped output sets, z = 0...100):
```
 z   :  0   10   20   30   40   50   60   70   80   90  100
 C3 clip .5 :  0    0    0    0    0    0   .1   .5   .5   .5   .5
 C2 clip .2 :  0    0    0   .2   .2   .2   .2   .2    0    0    0
 aggregate :  0    0    0   .2   .2   .2   .2   .5   .5   .5   .5
```
**Centre of gravity:** `Σ μ(z)·z / Σ μ(z)`
```
 numerator   = 0.2(30+40+50+60) + 0.5(70+80+90+100) = 36 + 170 = 206
 denominator = 0.2 x 4 + 0.5 x 4 = 0.8 + 2.0 = 2.8
 COG = 206 / 2.8 = 73.57  -> rainfall chance about 74%
```
(If the value at z = 100 is accidentally dropped, the answer wrongly becomes 156/2.3 = 67.8.)

### 6.2 2025-26 Q4: project risk, x (funding) = 70, y (staffing) = 40
```
 funding 70:  inadequate A1 = 0.0   marginal A2 = 0.2   adequate A3 = 0.5
 staffing 40: small B1 = 0.8        large B2 = 0.2
 R1: adequate OR small     = max(0.5, 0.8) = 0.8 -> risk LOW    clipped at 0.8
 R2: marginal AND large    = min(0.2, 0.2) = 0.2 -> risk MEDIUM clipped at 0.2
 R3: inadequate            = 0.0                 -> risk HIGH   clipped at 0.0
 z   :  0   10   20   30   40   50   60   70   80   90  100
 C1 clip .8 : .8   .8   .8   .7   .1    0    0    0    0    0    0
 C2 clip .2 :  0    0    0   .2   .2   .2   .2   .2    0    0    0
 aggregate : .8   .8   .8   .7   .2   .2   .2   .2    0    0    0
 numerator   = 0(.8) + 10(.8) + 20(.8) + 30(.7) + 40(.2) + 50(.2) + 60(.2) + 70(.2) = 89
 denominator = 0.8 x 3 + 0.7 + 0.2 x 4 = 3.9
 COG = 89 / 3.9 = 22.82  -> risk about 23%, i.e. low
```

### 6.3 2024-25 Q4: disease (Bayes, two symptoms)
```
 (1) p(C1|S1) = p(S1|C1)p(C1) / [p(S1|C1)p(C1) + p(S1|C2)p(C2)]
              = 0.6x0.2 / (0.6x0.2 + 0.3x0.8) = 0.12 / 0.36 = 0.3333    p(C2|S1) = 0.6667
 (2) numerators: C1: 0.6x0.7x0.2 = 0.084    C2: 0.3x0.2x0.8 = 0.048     sum = 0.132
     p(C1|S1,S2) = 0.084/0.132 = 0.6364     p(C2|S1,S2) = 0.3636
```

### 6.4 2025-26 Q3: intruder (Bayes, two evidences)
```
 (1) E1:  C1: 0.90x0.05 = 0.045   C2: 0.10x0.95 = 0.095   sum 0.14     -> H1 0.3214, H2 0.6786
 (2) E2:  H1: 0.80x0.05 = 0.040   H2: 0.05x0.95 = 0.0475  sum 0.0875   -> H1 0.4571, H2 0.5429
 (3) both: H1: 0.90x0.80x0.05 = 0.036   H2: 0.10x0.05x0.95 = 0.00475   sum 0.04075
           -> H1 0.8834, H2 0.1166
```
Lesson: each piece of evidence alone leaves H1 below 50%, but the two **together** make an intruder highly likely (88%), even with a 5% prior. Sequential updating gives the same answer (use the first posterior as the new prior).

### 6.5 2024-25 Q3: chaining (bonus, logic only)
Rules: R1 B&C→D, R2 A&E→B, R3 F→A, R4 G→H, R5 H&I→J. Facts: F, E, G, C, I.
**Forward chaining** (fire any rule whose conditions are all known, repeat until no new facts or D found):
1. R3: F known → add **A**. 2. R4: G known → add H (not needed for D). 3. R2: A and E known → add **B**. 4. R5: H and I known → add J (not needed). 5. R1: B and C known → add **D**. **D inferred.** (Facts now: F, E, G, C, I, A, H, B, J, D.)
**Backward chaining** (start from the goal, find a rule that concludes it, make its conditions sub-goals):
Goal D → R1 needs B and C. C is a fact ✓. Goal B → R2 needs A and E. E is a fact ✓. Goal A → R3 needs F. F is a fact ✓. All sub-goals proved → **D proved**. R4 and R5 are never touched, which is the advantage of backward chaining (goal-directed, fewer rules examined).

## 7. Not solved yet
- Search maps (figures) for 2024-25 Q1 and 2025-26 Q1: render the PDF page and read the edge costs, then trace BFS/DFS/UCS/A*.
- GA design outlines (encoding for routes = permutation of locations; fitness = total tour distance, minimise / 1/distance; selection, order crossover, swap mutation): write from the Week 3 notes.
- Text classification (Naive Bayes on bag-of-words), face detection (Haar cascade, `Week7_DETAILED_NOTES.md` section 2.2), RAG (Week 9/10), object detection (YOLO and R-CNN family, `Week7_DETAILED_NOTES.md` sections 4.6 and 4.8).
