# WEEK 3 GENETIC ALGORITHMS: Exam Notes, Seminar and Past-Paper Answers

> **How to use this file.** Read Part A once. In Parts B and C, cover each answer, try it in
> your notebook, then compare line by line. **Bold words are marking keywords**: use them
> in your answers.
>
> **Files used:** `Lecture W3 Genetic Algorithms.pdf` (59 slides), `Seminar W3 Genetic
> Algorithms.pdf`, `Lab W3 Genetic Algorithms.pdf`, the three notebooks (`GA_TSP`,
> `GA_8Queens`, `GA_MapColouring`) and `Readings_W3_Negnevitsky_C7.pdf`. "Slide n" means
> the lecture slide; "book" means Negnevitsky Ch. 7. Where the lecture uses a particular
> word or example, these notes use the same one, because the examiner wrote both.

---

## Where GAs sit in the exam

| Paper | Question | Marks | What they asked |
|---|---|---|---|
| 2024-25 | Q2 | 16 / 100 | Robot visits N workstations once, minimise moving time: **design a GA** |
| 2025-26 | Q2 | 10 / 60 | Warehouse picker route, minimise distance: specify (1) encoding, (2) fitness function, (3) genetic operations |
| 2025-26 | MCQ items 4-6 | (MCQ) | role of fitness function; role of mutation; why GAs for NP-hard problems |

Both written questions are **the same problem as Seminar Q3** (a route that visits every
place once, the Travelling Salesman Problem). Learn the Q3 answer and you have them.

---

# PART A: THE NOTES

## A0. The one sentence

> **A GA keeps a group of guesses, scores each one, lets the best ones mix to make new
> guesses, and repeats until the guesses are good.**

Cake analogy: bake 4 cakes from random recipes, taste them and score each one, throw away
the worst, make new recipes by mixing halves of the best ones, sometimes change one
ingredient at random, and repeat.

| Cake | Exam word |
|---|---|
| a recipe | **chromosome** / **individual** (one candidate solution) |
| one ingredient in the recipe | **gene** |
| the value of that ingredient | **allele** |
| the 4 cakes | **population** |
| the taste score | **fitness** |
| keeping the best, binning the worst | **selection** |
| half of one recipe + half of another | **crossover** |
| changing one ingredient at random | **mutation** |
| copying a great recipe unchanged | **cloning** / **elitism** |
| one round of baking | **generation** |

Lecture definitions (slides 16, 22, 23):
- **Chromosome:** represents an individual's **genotype** (the coded form, e.g. `011011`).
- **Population:** the collection of chromosomes that evolve from generation to generation.
- **Fitness:** the **phenotype**, the performance measurement of a chromosome.
  (Genotype codes for phenotype; it's a one-way mapping.)
- **Selection:** the fitter a chromosome, the more chance it has to be selected.
- **Crossover:** exchange the sub-sequences before and after a (usually random) position
  between two chromosomes.
- **Mutation:** modify a chromosome or part of it **stochastically** (randomly).
- The idea comes from **neo-Darwinism** (slides 12-15): **reproduction**, **mutation**,
  **competition and selection**, i.e. "**survival of the fittest**".

## A1. Why use a GA at all?

- Lecture slide 8 lists three kinds of optimisation method: **analytical**, **search** and
  **evolutionary** methods. GAs are for problems the first two can't handle.
- Many problems (route planning, scheduling, the Travelling Salesman Problem) are
  **NP-hard**: the **search space grows exponentially**, so **exhaustive search is
  infeasible** (MCQ item 6). Slide 9: 100 binary variables give 2^100 ≈ 10^30 solutions;
  a TSP round trip has n = 10: 181,000 routes, n = 20: about 10^16.
  (**Ambiguity:** the slide's n = 50 figure, 10^22, looks wrong. The number of round trips
  is (n − 1)!/2, which matches the n = 10 and n = 20 figures but gives about 3 × 10^62 for
  n = 50. In the exam, just say "grows factorially / exponentially".)
- **Complex objective functions** (slide 10): a function can have many **local minima**
  (the lowest point in its neighbourhood) and one **global minimum** (the lowest point
  overall). The slide's example has 760 local minima. Simple search gets stuck in a local
  minimum; a population spread over the space is less likely to.
- **Heavily constrained** real problems (slide 11): bounds and constraints on the variables.
- A GA is a **population-based, stochastic (random) search / optimisation** method inspired
  by **natural selection** ("survival of the fittest").
- It needs only a way to **score** a solution. No gradients, no formula for the answer.
- **It is not guaranteed to find the optimum.** It finds good solutions in reasonable time
  (a **heuristic** method).

## A2. The GA cycle (write this in every design answer)

```
1. INITIALISE  a random population of chromosomes (size P).
2. EVALUATE    the fitness of each chromosome.
3. REPEAT until a termination condition:
     a. SELECTION : choose parents, fitter ones more likely.
     b. CROSSOVER : combine pairs of parents into offspring (crossover rate, lecture: 80-95%).
     c. MUTATION  : make small random changes (mutation rate, lecture: 0.1-1%).
     d. EVALUATE  the offspring.
     e. REPLACE   the old population with the new one (optionally keep the best: elitism).
4. RETURN the best chromosome found.
Termination: fixed number of generations, OR a good-enough fitness,
             OR no improvement for k generations.
```

Lecture version (slide 24), short enough to write word for word:
1. Randomly generate an initial population of chromosomes.
2. Compute the fitness of each chromosome.
3. Generate a new generation by applying the genetic operators (selection, crossover and
   mutation).
4. Stop if requirements are satisfied, otherwise go to step 2.

### A2.1 The lecture's worked example: max f(x) = x², x = 0…31 (slides 18-21)

This is the same kind of calculation as Seminar Q1, so it's a second practice example.
5-bit strings, population 4.

| String | x | f(x) = x² | % of total |
|---|---|---|---|
| x1 = 01101 | 13 | 169 | 14.4 |
| x2 = 11000 | 24 | 576 | 49.2 |
| x3 = 01000 | 8 | 64 | 5.5 |
| x4 = 10011 | 19 | 361 | 30.9 |
| | | **total 1170, max 576** | |

**Roulette wheel selection** picks x1, x2, x2, x4: x2 is selected **twice**, x1 and x4 once,
and **x3 dies out**.
- **Crossover** of x1 and x2 after bit 2: 01|101 and 11|000 give **01000** (8) and **11101**
  (29).
- **Clone:** x2 = 11000 is copied unchanged.
- **Mutation:** x4 = 10011 mutates at bit 3 to **10111** (23).

| New string | x | f(x) |
|---|---|---|
| 01000 | 8 | 64 |
| 11101 | 29 | 841 |
| 11000 | 24 | 576 |
| 10111 | 23 | 529 |
| | | **total 2010, max 841** |

The slide's conclusion: "compared to the previous generation, **both max f(x) and overall
f(x) have been improved**" (1170 → 2010; 576 → 841). Your Week 3 quiz Q6 trap: the fitness
of 11000 is 24² = **576**, not 24.

## A3. The 3 things every "design a GA" question wants

1. **Encoding** (how one solution is written as a chromosome)
2. **Fitness function** (how one solution is scored; maximise or minimise?)
3. **Genetic operators** (**selection**, **crossover**, **mutation**), plus parameters and
   termination.

### A3.1 Encodings

Slide 35: "**Encoding is application-dependent**" and "**crucially important**: be aware of
the danger of incorrect or inappropriate encoding." The lecture's five encoding methods
(slides 36-37):

| Encoding (lecture name) | Looks like | Use it when | Example |
|---|---|---|---|
| **Binary encoding** | `100110101` | the answer is a number or yes/no choices | Seminar Q1, CNF (Seminar Q6) |
| **Symbolic encoding** (a **permutation** for routes) | `1354267` | the answer is an **order** of items, each used once | TSP, routes, 8-queens |
| **Real-valued encoding** | `(0.35, 0.44, 0.12, …)` | each gene is a real number | function optimisation |
| **Heterogeneous encoding** | `(0.42, 1011, A, strong)` | genes of mixed types | mixed design problems |
| **Tree encoding** | expression tree | the answer is a **formula/program** | genetic programming (Seminar Q2) |

(The map-colouring lab uses a list of integers, one colour number per region, which is
symbolic encoding with repeats allowed.)

**Binary to number:** position values from the right are 1, 2, 4, 8, 16, 32. Add the values
under each 1. Example: `011011` = 16 + 8 + 2 + 1 = 27.

### A3.2 Fitness function

- The fitness function **quantitatively evaluates how good a solution is** (MCQ item 4). It
  is the **interface between the GA and the real problem**: the only part you write fresh
  for each problem.
- **Maximise:** fitness = the value itself (Seminar Q1, CNF).
- **Minimise** a cost F (distance, time): slide 31 transforms it so that bigger is better,
  **f(x) = Fmax − F(x)** or **f(x) = 1 / F(x)** (the reciprocal). A shorter route gets a
  higher fitness. (The lab instead minimises the distance directly, `weights=(-1.0,)`.)
- **Constraints:** give invalid solutions a **penalty** (lower fitness) or fitness 0
  (maintenance scheduling).

### A3.3 Selection (choose parents)

Slide 38: fitter chromosomes are more likely to be selected and **gradually dominate the
population**; less fit ones have fewer chances to survive and **may be extinct**. The
lecture lists five methods:

1. **Roulette wheel selection** (slide 39): each chromosome's slice of the wheel is
   **proportional to its fitness**. Steps: compute f(x_i); compute running totals
   F(x1) = f(x1), F(x_(i+1)) = F(x_i) + f(x_(i+1)); pick a random r in [0, F(x_n)]; select the
   first x_i with F(x_i) > r; repeat.
   Worked example (Seminar Q1 population, total 48): A 6/48 = **12.5%**, B 27/48 = **56.25%**,
   C 9/48 = **18.75%**, D 6/48 = **12.5%**. Running totals: A 6, B 33, C 42, D 48. If r = 20,
   the first total above 20 is B's 33, so **B is selected**.
2. **Tournament selection** (slide 40): choose k individuals at random; pick the best with
   probability p, the 2nd best with p(1 − p), the 3rd with p(1 − p)², and so on.
   With k = 3 and p = 1 it is "**best of three**" (what the labs use, `tournsize=3`). Works
   whether you maximise or minimise.
3. **Scaling** (slide 41): change the fitness values to **maintain diversity** or tell apart
   very similar individuals: **rank** (replace fitness by rank), **linear** scaling,
   **truncation** scaling, **similarity** scaling (lower the scores of similar chromosomes).
4. **Steady-state selection** (slide 42): a few good chromosomes create offspring, which
   replace a few bad ones; **the rest of the population survives** unchanged.
5. **Elitism** (slide 43): the fittest chromosome is passed on **unchanged** and can never be
   replaced (extended form: keep the best m). **Pro:** it prevents losing the best solution
   found, so performance improves quickly or at least never gets worse. **Con:** it **may
   trap the algorithm in local optima**. (Cloning in Seminar Q1 is the same idea.)

### A3.4 Crossover (recombination)

The lecture's three crossovers (slide 44), with its own examples:

**1. One-point crossover:** cut both parents at the same site and swap the tails.
```
001|101011   (crossover after site 3)   ->  001|001101
111|001101                              ->  111|101011
```
**2. Two-point crossover:** two cut sites; swap the middle part (map-colouring lab,
`cxTwoPoint`).
```
0011|010|11  (sites 4 and 7)   ->  0011|011|11 = 001101111
1110|011|01                    ->  1110|010|01 = 111001001
```
**3. Uniform crossover:** each bit is copied at random from parent 1 or parent 2, sometimes
using a **control mask** (1 = take from parent 1, 0 = take from parent 2).

**Why one-point is wrong for routes:**
```
P1 = 1 2 3 | 4 5 6      P2 = 6 5 4 | 3 2 1
child = 1 2 3 | 3 2 1   -> cities 3, 2, 1 twice; 4, 5, 6 missing: INVALID route
```
**The lecture's TSP crossover (slide 32), use this one in the exam:** "the first part is
copied from one parent and the rest is taken **in the same order as in the other parent**."
```
x1 = 13|452     x2 = 12|543      (after bit 2)

child 1: copy "13" from x1; the cities still needed are 2, 4, 5;
         take them in the order they appear in x2 (1 2 5 4 3): 2, 5, 4   ->  13254
child 2: copy "12" from x2; still needed 3, 4, 5;
         order in x1 (1 3 4 5 2): 3, 4, 5                               ->  12345
```
Both children visit every city exactly once. This is a form of **order crossover**. The lab
code uses **PMX** (`tools.cxPartialyMatched`, partially matched crossover), which also keeps
the route valid; naming it is a bonus.

### A3.5 Mutation

| Mutation | What it does | Encoding | Source |
|---|---|---|---|
| **Bit inversion** | selected bits are inverted: `111001101` → `110001111` (bits 3 and 8) | binary | slide 45 |
| **Gaussian mutation** | x' = x + ε, with ε drawn from a normal distribution, mean 0, standard deviation σ | real-valued | slide 45 |
| **Swap two cities** | "randomly exchange the positions of two cities": `12345`, bits 2 and 5 → `15342` | permutation (TSP) | slide 32 |
| **Replace a gene from its pool** | e.g. unit 1 `1100` → `0110` | maintenance scheduling | slide 52 |
| **Shuffle indexes** | each position swapped with probability indpb (`mutShuffleIndexes`) | permutation | lab code |
| **Uniform integer** | replace a gene by a random allowed value (`mutUniformInt`) | integer list | lab code |
| Inversion (extra) | reverse a segment: `1 2 3 4 5` → `1 4 3 2 5`, untangles crossing routes | permutation | your Week 3 quiz |

**Why mutation matters:** it **introduces and maintains genetic diversity**, so the GA
avoids **premature convergence** to a **local optimum** (MCQ item 5). Too little → the
population all looks the same and stops improving. Too much → random search.

### A3.6 Parameters (slide 46)

| Parameter | Lecture guidance | Book (Negnevitsky) | Lab code |
|---|---|---|---|
| **Population size** | application-dependent (fitness, chromosome size) and limited by computing resources | larger finds better solutions but runs slower | 500 (TSP), 300 (8-queens) |
| **Crossover rate** | **high, e.g. 80-95%** | 0.7 "generally produces good results" | 0.7, 0.5, 0.8 |
| **Mutation rate** | **low, e.g. 0.1-1%** | 0.001 | per individual 0.2 (`mutpb`), per gene 0.05 (`indpb`) |

**Ambiguity:** the sources give different numbers. In the exam, quote the **lecture's**
values (crossover 80-95%, mutation 0.1-1% per gene) and say "tuned by experiment". The lab's
`mutpb = 0.2` is the chance that an *individual* is mutated, not each gene, so it does not
contradict the lecture.

### A3.7 Exploration vs exploitation

- **Selection** and **crossover** exploit: they push the population towards good solutions.
- **Mutation** explores: it tries new areas.
- A good GA balances the two. Write this sentence in "discuss" answers.

## A4. Genetic programming (GP), for Seminar Q2 (slides 53-58, book §7.7)

- GP is **an extension of GAs** that creates **computer programs** as the solution (a GA's
  solutions are usually strings of numbers or symbols). It uses the **same operators**:
  selection, crossover and mutation.
- **Lecture example: discover the Pythagorean Theorem**, c = √(a² + b²), from a table of
  right triangles (fitness cases), e.g. a = 3, b = 5, c = 5.83; a = 4, b = 3, c = 5.00.
- **Terminal set:** a and b (the leaves of the tree).
- **Function set:** + − × / and sqrt (the internal nodes).
- **Tree encoding** with these nodes. The correct answer as a tree:
```
        sqrt
          |
          +
        /   \
       ×     ×
      / \   / \
     a   a b   b
```
- **Fitness: sum of absolute errors** over the fitness cases. **The smaller the sum, the
  better** (0 = perfect). Slide 56 asks how to use an error for selection: transform it so
  that bigger is better, e.g. 1 / (1 + error), or use tournament selection, which only needs
  to compare which is smaller.
- **Crossover** (slide 57): **randomly choose a sub-tree from each parent and exchange the
  sub-trees.** Children can be a different size from their parents (**variable encoding
  length**). The book adds that the result is always a valid program, whatever crossover
  points are chosen.
- **Mutation** (slide 58): **function mutation** (replace a function by another function,
  e.g. × → +) or **terminal mutation** (replace a terminal by another terminal, e.g. a → b).
  A function can only be replaced by a function, and a terminal only by a terminal.
- Book: with a population of 500 programs, the correct expression appeared by the **4th
  generation**. GP's advantage over GAs: it is **not limited to a fixed-length coding**.
  Difficulty: no proof it scales up to large programs, and long run times.
- Finding a formula that fits data like this is called **symbolic regression** (quiz Q20).

## A5. The three labs (what they show)

| Lab | Encoding | Fitness (all minimise, `weights=(-1.0,)`) | Operators | Result in repo notes |
|---|---|---|---|---|
| TSP, 17 cities | permutation of cities | total tour distance | PMX, shuffle-index mutation (indpb 0.05), tournament k=3; pop 500, pc 0.7, pm 0.2, 50 gens | 2085, the known optimum |
| 8-queens | permutation: position = column, value = row | number of diagonal clashes (0 = solved) | PMX, shuffle-index (indpb 2/8), tournament k=3 | 0 clashes |
| Map colouring, 11 regions, 4 colours | list of colour numbers | number of neighbouring pairs with the same colour | two-point crossover, uniform-int mutation, tournament k=3 | small settings: 1 clash; bigger population and more generations: 0 |

**8-queens: the lab's three encoding schemes** (a good "evaluate the encoding" answer):

| Scheme | Chromosome | Constraints satisfied automatically | Left for the GA |
|---|---|---|---|
| 1 | (x0, y0), …, (x7, y7), all random | none | row, column, diagonal |
| 2 | (y0, …, y7), random; queen i in column i | **column** | row, diagonal |
| 3 | (y0, …, y7), a **permutation** of 0-7 | **column and row** | diagonal only |

"Clearly scheme 3 would be the best." Fitness = number of queens attacking each other on
the 15 falling diagonals (index x + y) and 15 rising diagonals (index x − y + 7); 0 means
solved. There are 92 solutions. The lab report also asks you to solve **12-queens**.

**Lab report requirements** (all three tasks): explain the design (encoding, fitness,
operators); complete the program and produce a solution; for TSP, compare with the optimum
(OptDistance = 2085).

**Lesson (write this in a discussion):** the permutation encoding in 8-queens removes row
and column clashes automatically, so a clever encoding makes the problem easier. The map
colouring run shows a GA is **not guaranteed** to find the optimum; the result depends on
**population size, number of generations and operator rates**.

## A6. Strengths and weaknesses

Lecture slide 47 (quote these):

| Pros | Cons |
|---|---|
| **efficient when the search space has many local optima** | **definition of fitness can be tricky** |
| **less likely to get stuck on local minima or maxima** | **computationally expensive** |
| **various data representations** | **satisfactory solutions rather than optimal solutions** |
| **computation can be parallelised** | |

Extra points: sensitive to parameters (population size, crossover and mutation rates,
generations); **premature convergence**; the book warns that a bit-string coding can change
the nature of the problem ("there is always a danger that the coded representation
represents a problem that is different from the one we want to solve").

## A7. Template for ANY "design a GA" question (memorise the headings)

```
1. Encoding:   what one chromosome is + an example + why it guarantees valid solutions.
2. Fitness:    the formula, written with symbols + maximise/minimise + a tiny worked example.
3. Operators:
   - Initialisation: P random chromosomes.
   - Selection: tournament (k = 3) or roulette wheel; elitism keeps the best.
   - Crossover: which one + why it keeps solutions valid + crossover rate (80-95%).
   - Mutation: which one + why (diversity) + mutation rate (0.1-1%).
   - Termination: G generations or no improvement for k generations.
   - Return the best chromosome.
```

---

# PART B: SEMINAR W3 QUESTIONS, FULL ANSWERS

## Seminar Q1. The bitstring GA (the one we did together)

:::question SEMINAR W3, QUESTION 1
A simple Genetic Algorithm is designed to find the maximum value of f(x) = x if 0 ≤ x ≤ 32, and f(x) = 64 − x if 32 < x ≤ 63.
x = 0, 1, …, 63 is encoded with a bitstring of length 6, f(x) is used as the fitness function, and single-point crossover and bitwise mutation are adopted for the genetic operations. The initial, randomly generated population is: A 111010, B 011011, C 001001, D 000110.
(1) Evaluate the fitness of each chromosome in the initial population, the overall fitness of the whole generation, and identify the best individual chromosome.
(2) After applying the selection operator, chromosomes A and B are chosen as parents to cross over after the third bit to produce chromosomes E and F. State the bitstrings E and F, and evaluate their fitness.
(3) Chromosomes B and C are selected to clone themselves into the next generation. Chromosome D is not selected and therefore becomes extinct. After crossover and cloning, offspring C is selected to mutate at the first bit to form Cm. State the bitstring Cm and evaluate its fitness.
(4) State the new generation of chromosomes that results after the selection, crossover, clone and mutation steps performed in parts (i), (ii) and (iii). Evaluate the overall fitness of the generation and identify the best individual chromosome.
:::

### Model answer

**Method.** Each chromosome is a **6-bit binary string**. To **decode** it, the bit positions
from left to right are worth 32, 16, 8, 4, 2, 1; x is the sum of the values under the 1s.
The **fitness** is f(x): if x ≤ 32 then f(x) = x, otherwise f(x) = 64 − x. The GA is
**maximising** f(x), so the **best individual** is the one with the **highest fitness**.
(The maximum possible is f(32) = 32, at chromosome 100000.)

**(1) Fitness of the initial population**

| Chromosome | Bits | Decoding (32 16 8 4 2 1) | x | Rule | **Fitness** |
|---|---|---|---|---|---|
| A | 111010 | 32 + 16 + 8 + 2 | 58 | 58 > 32, so 64 − 58 | **6** |
| B | 011011 | 16 + 8 + 2 + 1 | 27 | 27 ≤ 32, so x | **27** |
| C | 001001 | 8 + 1 | 9 | 9 ≤ 32, so x | **9** |
| D | 000110 | 4 + 2 | 6 | 6 ≤ 32, so x | **6** |

**Overall fitness** = 6 + 27 + 9 + 6 = **48**.
**Best individual: B** (fitness 27), because it has the highest fitness and the GA maximises f(x).

**(2) Single-point crossover of A and B after the third bit**

In **single-point crossover**, both parents are cut at the same **crossover point** and
their **tails are swapped**.
```
A = 111 | 010          E = head of A + tail of B = 111 | 011 = 111011
B = 011 | 011          F = head of B + tail of A = 011 | 010 = 011010
```

| Offspring | Bits | Decoding | x | Rule | **Fitness** |
|---|---|---|---|---|---|
| E | 111011 | 32 + 16 + 8 + 2 + 1 | 59 | 59 > 32, so 64 − 59 | **5** |
| F | 011010 | 16 + 8 + 2 | 26 | 26 ≤ 32, so x | **26** |

**(3) Cloning and bitwise mutation**

**Cloning** copies B and C unchanged into the next generation. D was **not selected**, so it
**becomes extinct** (it leaves no copy at all). **Bitwise mutation** flips one bit: the
cloned C mutates at the **first bit**, 0 → 1.
```
C  = 0 01001
     ^ first bit flipped 0 -> 1
Cm = 1 01001 = 101001
```
Decoding: 32 + 8 + 1 = 41. Since 41 > 32, **fitness = 64 − 41 = 23**.

**(4) The new generation**

| New member | Where it came from | Bits | x | **Fitness** |
|---|---|---|---|---|
| E | crossover of A and B | 111011 | 59 | 5 |
| F | crossover of A and B | 011010 | 26 | 26 |
| B | clone | 011011 | 27 | 27 |
| Cm | clone of C, mutated at bit 1 | 101001 | 41 | 23 |

The new generation is **{E, F, B, Cm}**. The population size stays at **4**. A and C do not
appear themselves: A only passed its genes to E and F, and C's copy became Cm. D is extinct.

**Overall fitness** = 5 + 26 + 27 + 23 = **81**.
**Best individual: B** (27).

**Discussion (gets the explanation marks).** The overall fitness rose from **48 to 81**:
**selection** removed the weakest chromosome (D), **crossover** combined parts of good
parents (F = 26), and **mutation** created new variety (Cm = 23, far better than C's 9). The
best individual did not improve this generation (still B = 27), which is normal: a GA
improves the population **on average**, and finding the optimum (32, `100000`) can take
more generations.

**Where it says B is cloned:** part (3) of the question, "Chromosomes **B and C** are
selected to clone themselves into the next generation."

## Seminar Q2. Genetic programming to discover sin(x + y) = sin x cos y + cos x sin y

:::question SEMINAR W3, QUESTION 2
The Angle Sum and Difference Identities in trigonometry indicate that a trigonometric function of a sum or difference of two angles can be evaluated by simple arithmetic operations upon the trigonometric functions of the individual angles. For example sin(x + y) = sin(x) × cos(y) + cos(x) × sin(y).
Describe how you would design a software program using genetic programming to discover these identities.
:::

### Model answer

**Approach:** use the same method as the lecture's **Pythagorean Theorem** example
(slides 53-58), changing only the terminals, functions and fitness cases.

1. **Representation:** **tree encoding**; each individual is an **expression tree** (a
   program).
   - **Terminal set** (leaves): sin x, cos x, sin y, cos y, and small constants (e.g. 1, −1).
     (Alternative: terminals x, y with sin and cos in the function set; that makes the search
     larger.)
   - **Function set** (internal nodes): + − × / (as in the lecture's Pythagorean example;
     protect / against division by zero).
   - The target answer as a tree:
```
              +
           /     \
          ×       ×
         / \     / \
     sin x cos y cos x sin y
```
2. **Training data (fitness cases):** generate e.g. 100 random pairs (x, y) in [0, 2π] and
   compute the **target** value t = sin(x + y) for each.
3. **Fitness function:** as in the lecture, the **sum of absolute errors** over the fitness
   cases, **Error = Σ |tree(x_i, y_i) − sin(x_i + y_i)|**. **The smaller the better**; 0 (or
   below a tiny tolerance like 10⁻⁶) means the identity has been found. For roulette
   selection, convert it to fitness = 1 / (1 + Error); tournament selection can use the error
   directly.
4. **Initialisation:** random trees up to a maximum depth (e.g. ramped half-and-half).
5. **Selection:** roulette wheel or tournament selection, with elitism (copy the best tree).
6. **Crossover:** **randomly choose a sub-tree from each parent and exchange the
   sub-trees** (slide 57). Children can have a different size (variable length).
7. **Mutation:** **function mutation** (e.g. × → +) or **terminal mutation** (e.g. sin x →
   cos y). A function is only replaced by a function, a terminal by a terminal (slide 58).
8. **Bloat control:** limit tree depth/size, so trees don't grow huge without improving
   (e.g. add a small penalty for size).
9. **Termination:** stop when fitness ≈ 0 or after G generations. Then **simplify** the best
   tree and check it on new (x, y) values not used in training.
10. **Other identities:** change the target to cos(x + y), sin(x − y), etc.

## Seminar Q3. Delivery route for N parcels (same as both past papers)

:::question SEMINAR W3, QUESTION 3
Delivery route scheduling. A postal worker needs to deliver N parcels to different addresses. Assuming the distances between these addresses and the branch are known, explain how you would design a genetic algorithm to find the shortest route for delivery. You need to specify: (1) the encoding method; (2) the fitness function; (3) the genetic operators.
:::

### Model answer

This is a **Travelling Salesman Problem (TSP)**: visit every address **exactly once**,
starting and ending at the branch (index 0), with minimum total distance. It is **NP-hard**:
there are N! possible orders (N = 20 gives 2.4 × 10^18), so **exhaustive search is
infeasible** and a GA is suitable.

**(1) Encoding: permutation encoding.**
A chromosome is a **permutation** of the address numbers 1..N. Each **gene** is one address;
the **order** of genes is the delivery order. The branch is not in the chromosome, because
the route always starts and ends there. Example for N = 5: `[3, 1, 5, 2, 4]` means
branch → 3 → 1 → 5 → 2 → 4 → branch. A permutation guarantees every address is visited
**exactly once**.

**(2) Fitness function.** With d(i, j) the known distance and chromosome [c1, …, cN]:
```
D = d(0, c1) + d(c1, c2) + ... + d(c(N-1), cN) + d(cN, 0)
Fitness = 1 / D   (maximise)     or equivalently minimise D directly
```
Shorter route → larger fitness.

**(3) Genetic operators.**
- **Initialisation:** P random permutations (e.g. P = 100-500).
- **Selection:** **roulette wheel selection** on fitness 1/D (the lecture's choice for TSP,
  slide 32), or **tournament selection** (best of 3, as in the lab). **Elitism:** copy the
  best route unchanged.
- **Crossover** (lecture slide 32, crossover rate ≈ 80-95%): randomly choose a cut point;
  **copy the first part from one parent and take the rest in the same order as in the
  other parent.** Example: x1 = 13|452, x2 = 12|543 → 13254 and 12345. The child is always a
  **valid permutation**; ordinary one-point crossover would repeat some addresses and miss
  others. (This is order crossover; the lab code uses PMX, which does the same job.)
- **Mutation** (slide 32, mutation rate ≈ 0.1-1%): **randomly exchange the positions of two
  addresses**, e.g. 12345 → 15342 (positions 2 and 5). Inversion (reversing a segment) also
  works and untangles crossing paths. Keeps **diversity** and avoids **premature
  convergence**.
- **Termination:** after G generations (e.g. 500) or when the best D hasn't improved for
  k generations. Return the shortest route found.

## Seminar Q4. M postal workers, N parcels each

:::question SEMINAR W3, QUESTION 4
Delivery route scheduling with multiple carriers. For the same problem in the previous question, there are M postal workers in the branch and each of them is to be allocated N parcels to deliver (note the total number of parcels is M×N). How would you design a genetic algorithm to minimise the overall distance travelled by all the M workers? Again, you need to specify: (1) the encoding method; (2) the fitness function; (3) the genetic operators.
:::

### Model answer

The GA must decide two things at once: **which parcels go to which worker** and **in what
order each worker delivers them**.

**(1) Encoding:** one **permutation** of all M×N parcel addresses, read as **M consecutive
blocks of N genes**. Block k is worker k's route, in order. Because every worker gets exactly
N parcels, the block boundaries are fixed and need no extra genes.
Example, M = 2, N = 3: `[4, 1, 6 | 2, 5, 3]` means worker 1: branch → 4 → 1 → 6 → branch;
worker 2: branch → 2 → 5 → 3 → branch. A permutation guarantees every parcel is delivered
**exactly once by exactly one worker**.

**(2) Fitness:**
```
D_k   = d(0, first) + (sum of distances along block k) + d(last, 0)
Total = D_1 + D_2 + ... + D_M
Fitness = 1 / Total  (maximise), or minimise Total
```
(The question asks for overall distance. If fairness mattered as well, you could add a
penalty for the longest route, but that is not asked.)

**(3) Operators:**
- **Selection:** tournament (k = 3) with elitism.
- **Crossover:** the lecture's TSP crossover (copy the first part from one parent, take the
  rest in the other parent's order) **on the whole permutation**. It stays a valid
  permutation, so the blocks always contain N distinct parcels each.
- **Mutation:** (a) **swap two genes**. If both are in one block, the worker's order changes;
  if they're in different blocks, two workers exchange parcels (each still has N).
  (b) **Inversion** inside one block to improve one worker's order.
- **Termination and parameters** as in Q3.

## Seminar Q5. Maintenance scheduling of 7 power units

:::question SEMINAR W3, QUESTION 5
There are seven power units in a power plant to be maintained in four equal intervals. The maximum loads expected during these intervals are 80, 90, 65 and 70 MW. Unit capacities (MW) and maintenance durations (intervals): unit 1: 20 MW, 2; unit 2: 15 MW, 2; unit 3: 35 MW, 1; unit 4: 40 MW, 1; unit 5: 15 MW, 1; unit 6: 15 MW, 1; unit 7: 10 MW, 1. Assume that (a) maintenance starts at the beginning of an interval and continues through to the end of the same or an adjacent interval; (b) the net reserve, defined by the total capacity of the units in use minus the maximum expected load, must be greater than or equal to zero at any interval. Describe how you would design a genetic algorithm to solve this maintenance problem. You need to specify the encoding method, the fitness function and the genetic operators.
:::

### Model answer

This is the lecture's worked example (slides 48-52) and the book's case study (§7.5).
I re-checked the numbers by computer.

**Facts:** total capacity = 20 + 15 + 35 + 40 + 15 + 15 + 10 = **150 MW**. Every unit must be
maintained once; units 1 and 2 need **2 consecutive intervals**, the others 1.

**(1) Encoding:** a chromosome has **7 genes, one per unit**. Each gene is a **4-bit pattern**,
one bit per interval, where 1 means "under maintenance in that interval".
- Units 1, 2 (2 intervals) can only be: `1100`, `0110`, `0011`
- Units 3-7 (1 interval) can only be: `1000`, `0100`, `0010`, `0001`

Lecture's example chromosome (slide 50): `0110 0011 0001 1000 0100 0010 1000` (units 1 to
7). The chromosome is **28 bits** long (7 genes × 4 bits). Because genes are only chosen from these lists, every chromosome automatically satisfies the
**duration** constraint (a). (A simpler alternative: an integer gene = the start interval of
each unit.)

**(2) Fitness:** for each interval t,
```
net reserve(t) = 150 − (capacity of units under maintenance in t) − load(t)
Fitness = the MINIMUM net reserve over the 4 intervals   (maximise)
If any net reserve < 0 the schedule breaks constraint (b): fitness = 0 (or a large penalty).
```
**Worked example 1, the lecture's chromosome** (slide 51 adds up the units **in use**):

| Interval | Units in maintenance | Units in use | Capacity in use | Load | **Net reserve** |
|---|---|---|---|---|---|
| 1 | 4, 7 | 1, 2, 3, 5, 6 | 20+15+35+15+15 = 100 | 80 | **20** |
| 2 | 1, 5 | 2, 3, 4, 6, 7 | 15+35+40+15+10 = 115 | 90 | **25** |
| 3 | 1, 2, 6 | 3, 4, 5, 7 | 35+40+15+10 = 100 | 65 | **35** |
| 4 | 2, 3 | 1, 4, 5, 6, 7 | 20+40+15+15+10 = 100 | 70 | **30** |

Fitness = min(20, 25, 35, 30) = **20** (the slide's answer).

**Worked example 2, a better chromosome:** `1100 1100 0010 0001 0010 0001 1000`

| Interval | Units in maintenance | MW off | Capacity in use | Load | **Net reserve** |
|---|---|---|---|---|---|
| 1 | 1, 2, 7 | 20+15+10 = 45 | 105 | 80 | **25** |
| 2 | 1, 2 | 35 | 115 | 90 | **25** |
| 3 | 3, 5 | 50 | 100 | 65 | **35** |
| 4 | 4, 6 | 55 | 95 | 70 | **25** |

Fitness = min(25, 25, 35, 25) = **25**. A computer search over all 9,216 valid schedules
confirms that **25 is the best possible**, which matches the book's final result.
A bad schedule, e.g. units 3 and 4 both in interval 2 with units 1, 2:
150 − (20+15+35+40) − 90 = **−50 < 0**, which is infeasible, so its fitness is 0.

**Why the minimum?** Maximising the smallest reserve makes the **worst interval as safe as
possible**, rather than leaving one interval with almost no spare power.

**(3) Operators:**
- **Selection:** **roulette wheel selection** (slide 52).
- **Crossover:** "randomly choose a **gene site**, and then exchange the sub-string of the two
  chromosomes" (slide 52), i.e. **one-point crossover at gene boundaries only**, so each
  4-bit pattern stays whole and valid. Example: cut after unit 3, swap the patterns of
  units 4-7 between the parents.
- **Mutation:** "randomly choose a gene site, and then **replace it with another randomly
  selected gene from its gene pool**" (slide 52), i.e. another pattern from that unit's list
  (e.g. unit 1: `1100` → `0110`). A plain bit flip could break a pattern (`1100` → `1110`),
  so it is avoided.
- **Termination and tuning:** fixed generations or no improvement. The book's runs: with
  20 chromosomes the best minimum reserve was 15 MW (50 generations) and 20 MW (100
  generations); with **100 chromosomes it reached 25 MW**, and still 25 MW when the
  mutation rate went from 0.001 to 0.01, so the book concludes the **optimum (25 MW)** was
  found. Lesson: **population size matters**, and rerun with different mutation rates to
  check.

## Seminar Q6. CNF satisfaction (SAT)

:::question SEMINAR W3, QUESTION 6
An expression of propositions is in Conjunctive Normal Form (CNF) when it is a sequence of clauses joined by an AND (∧) relation, where each of the clauses is in the form of a disjunction, the OR (∨), of literals. Example: (¬a ∨ c) ∧ (¬a ∨ c ∨ ¬e) ∧ (¬b ∨ c ∨ d ∨ ¬e) ∧ (a ∨ ¬b ∨ c) ∧ (¬e ∨ f). The CNF satisfaction problem is one where an assignment of true or false must be given to each of the literals in a CNF, so that the CNF evaluates to true. In the above example, the assignment 000000 (for abcdef respectively) is a solution. Describe how you would design a genetic algorithm to solve the CNF satisfaction problem.
:::

### Model answer

**(1) Encoding: binary.** One bit per variable, in a fixed order (here a b c d e f):
1 = true, 0 = false. Example `110010` means a = T, b = T, c = F, d = F, e = T, f = F.

**(2) Fitness:** the **number of satisfied clauses** (maximise). With 5 clauses the maximum
is 5; fitness 5 means the whole CNF is true, so the problem is solved.
(Why not just "true/false"? That gives no hint of which assignments are *close*; counting
clauses gives the GA a gradient to climb.)

Worked example for `110010`:

| Clause | Value | Satisfied? |
|---|---|---|
| ¬a ∨ c | F ∨ F | no |
| ¬a ∨ c ∨ ¬e | F ∨ F ∨ F | no |
| ¬b ∨ c ∨ d ∨ ¬e | F ∨ F ∨ F ∨ F | no |
| a ∨ ¬b ∨ c | T ∨ F ∨ F | **yes** |
| ¬e ∨ f | F ∨ F | no |

Fitness = **1** out of 5. For `000000` every clause has a true literal (¬a, ¬a, ¬b, ¬b, ¬e),
so fitness = **5** = solution, as the question says.

**(3) Operators:** tournament or roulette selection with elitism; **single-point or uniform
crossover** (any bitstring is valid); **bit-flip mutation** with probability ≈ 1/n per bit.
**Termination:** stop as soon as fitness = number of clauses (a solution) or after G
generations (then report "no solution found", since the GA can't prove none exists).

---

# PART C: PAST-PAPER QUESTIONS

## 2024-25 Q2 (16 marks). Robot visiting N workstations

:::question CS5807 EXAMINATION 2024-25, QUESTION 2 (16 marks)
A robot in a manufacturing plant needs to perform tasks at N different workstations. Given the time it takes to move between each pair of workstations, design a genetic algorithm to determine the optimal sequence of visiting all workstations once, minimising the total time spent moving between stations.
:::

### Model answer (16 marks, so give every heading plus an example)

**Problem type.** Find an order visiting every workstation **exactly once** with minimum
total move time: a **TSP-like permutation problem**, **NP-hard** (N! orders), so a GA is a
suitable heuristic. **Assumption** (the question doesn't say): the robot does not return
to its start, so the route is an open path. If it must return, add the time of the last leg
back to the first station.

**1. Encoding: permutation.** A chromosome is a permutation of 1..N; gene i is the i-th
station visited. Example N = 4: `[1, 2, 3, 4]`. Valid by construction (each station once).

**2. Fitness.** With t(i, j) the given move time:
```
T(chromosome) = t(c1, c2) + t(c2, c3) + ... + t(c(N-1), cN)
Fitness = 1 / T  (maximise)
```
Small worked example: times t(1,2) = 4, t(1,3) = 7, t(1,4) = 3, t(2,3) = 2, t(2,4) = 6,
t(3,4) = 5.
- `[1, 2, 3, 4]`: T = 4 + 2 + 5 = 11, fitness = 1/11 = 0.091
- `[3, 1, 4, 2]`: T = 7 + 3 + 6 = 16, fitness = 1/16 = 0.063
- so `[1, 2, 3, 4]` is fitter. (The best for this example is `[3, 2, 1, 4]`, T = 9.)

**3. Genetic operators.**
- **Initial population:** P random permutations (e.g. 100).
- **Selection:** tournament (k = 3), or roulette wheel with P(i) = fitness_i / Σ fitness;
  **elitism** keeps the best route.
- **Crossover (rate 80-95%):** the lecture's TSP crossover: copy the first part from one
  parent, fill the rest in the order of the other parent. Example x1 = 13|452, x2 = 12|543 →
  13254, 12345. One-point crossover would create invalid sequences with repeated or missing
  stations.
- **Mutation (rate 0.1-1%): swap** two stations (or invert a segment), e.g.
  `[1, 2, 3, 4]` → swap positions 3 and 4 → `[1, 2, 4, 3]`, T = 4 + 6 + 5 = 15. Keeps
  **diversity**, avoids **premature convergence**.
- **Replacement and termination:** the offspring form the new generation; stop after G
  generations or no improvement for k generations; return the route with the smallest T.

**4. Evaluation (for the last few marks).** The GA gives a good, though **not guaranteed
optimal**, sequence much faster than trying all N! orders. Run it several times with
different random seeds and tune the population size and the crossover and mutation rates;
the labs and the book's maintenance runs showed the result depends on them.

## 2025-26 Q2 (10 marks). Warehouse picker

:::question CS5807 EXAMINATION 2025-26, SECTION II QUESTION 2 (10 marks)
A picker working in a warehouse needs to collect items from various locations for a customer order. Design a Genetic Algorithm to find the best route by minimising the total travel distance. Specify: (1) encoding method (2) fitness function (3) generic operations.
:::

### Model answer

**Assumption:** the picker starts and ends at the packing/dispatch point (call it 0), and the
distances d(i, j) between all locations are known.

**(1) Encoding:** **permutation** of the K item locations 1..K (each gene = one location; the
order = picking order). Example `[4, 2, 5, 1, 3]` = 0 → 4 → 2 → 5 → 1 → 3 → 0. Each location
is visited exactly once.

**(2) Fitness:**
```
D = d(0, c1) + Σ d(c_i, c_(i+1)) + d(cK, 0)
Fitness = 1 / D (maximise)  -  shorter route = fitter
```

**(3) Generic operations:**
- **Selection:** tournament (k = 3) or roulette wheel; elitism keeps the best route.
- **Crossover** (rate 80-95%): copy the first part from one parent, the rest in the other
  parent's order (keeps a valid permutation).
- **Mutation** (rate 0.1-1%): swap two locations, maintaining diversity.
- **Termination:** fixed number of generations or no improvement; output the shortest route.

## 2025-26 MCQ items 4-6

:::question CS5807 EXAMINATION 2025-26, SECTION I, ITEMS 4-6
Item 4. What is the primary role of the fitness function in a Genetic Algorithm? (a) To represent a potential solution as a chromosome. (b) To create new offspring from parent chromosomes. (c) To ensure genetic diversity within the population. (d) To quantitatively evaluate how well an individual solution solves the target problem.
Item 5. What is the primary purpose of the mutation operator in a Genetic Algorithm? (a) To combine the best features of two high-performing parent solutions. (b) To directly and consistently improve the fitness of every individual it is applied to. (c) To ensure the fittest individuals from a population are passed on to the next generation. (d) To introduce and maintain genetic diversity, helping to avoid premature convergence to a local optimum.
Item 6. Why are Genetic Algorithms often applied to NP-hard problems like the Travelling Salesman Problem? (a) Because these problems have a single, easily identifiable global optimum. (b) Because the size of the search space grows exponentially, making exhaustive search methods infeasible. (c) Because an analytical formula exists to calculate the optimal solution directly. (d) Because they guarantee finding the mathematically optimal solution in a finite number of generations.
:::

My answers (not an official key):
- **Item 4: (d).** (a) is the encoding, (b) is crossover, (c) is mutation.
- **Item 5: (d).** (a) is crossover; (c) is elitism; (b) is false, because mutation is random
  and often makes fitness worse.
- **Item 6: (b).** (d) is the trap: GAs do **not** guarantee the optimum.

---

# PART D: ONE-PAGE REVISION

- **Cycle:** initialise → evaluate → [select → crossover → mutate → evaluate → replace] →
  stop → best.
- **Design answer:** **encoding**, **fitness**, **operators** (selection, crossover, mutation,
  termination). Always give an example chromosome and a fitness formula.
- **Routes:** symbolic (permutation) encoding; fitness 1/F or Fmax − F; crossover = copy first
  part, rest in the other parent's order; mutation = swap two cities.
- **Numbers:** binary; fitness = f(x); single-point crossover; bit-flip.
- **Constraints:** penalty or fitness 0 for invalid solutions; design operators that keep
  solutions valid.
- **Mutation = diversity**, avoids premature convergence. **Selection = exploitation.**
- **Satisfactory rather than optimal solutions**; depends on population size, crossover
  rate (80-95%), mutation rate (0.1-1%) and generations.

**Common mistakes (from our session):**
- Writing the 32 from the rule into the sum: for x = 58 the fitness is 64 − **58**, not 64 − 32.
- "Extinct" means **removed**, not turned into `000000`.
- Cloned chromosomes (B) **are** in the next generation; parents that only crossed over (A)
  are not.
- Using single-point crossover for routes: it repeats places.
