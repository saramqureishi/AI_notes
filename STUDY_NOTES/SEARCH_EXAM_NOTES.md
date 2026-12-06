# SEARCH: Complete Exam Notes, Worked Seminar and Past-Paper Answers

> **How to use this file.** Read Part A once. Then, for every worked question in Parts B-D:
> cover the solution, try it in your notebook, then uncover and compare line by line.
> Every trace in this file was re-checked by `week2/verify_search_traces.py`
> (run `python3 week2/verify_search_traces.py`; the numbers match).
>
> **Marks are for explanation.** In every answer, write the *rule* you are using before you
> use it, show the frontier after every step, and finish with the path, the cost and one
> sentence explaining *why* this algorithm gave this answer.

---

## Where search sits in the exam

| Paper | Question | Marks | What they asked |
|---|---|---|---|
| 2024-25 | Q1 | 16 / 100 | 6-city graph, City 1 to City 5: BFS, DFS (alphabetic), UCS, A* |
| 2025-26 | Q1 | 12 / 60 | Small Romania map, Sibiu to Bucharest: BFS, DFS (alphabetic), UCS, A* |
| 2025-26 | MCQ items 1-3 | (MCQ) | BFS optimal when? DFS advantage? A* needs which property? |

Both written questions are **the same task on a different map**. If you can do the 6-city
graph you can do any map they give you.

---

# PART A: THE NOTES

## A0. The one sentence that makes everything else make sense

> **Every search algorithm is the same loop: take one node out of a waiting list, look at
> its neighbours, put the new ones on the waiting list. The algorithms differ ONLY in which
> node they take out next.**

Everyday picture: you are looking for a friend in a shopping centre. You carry a notebook
with two pages.

- **Page 1: "Places I could go next"** = the **frontier** (the lecturer also calls it the
  **queue**, written `Q:` on the slides).
- **Page 2: "Places I've finished with"** = the **explored set** (written `S:` or
  `Explored:` on the slides).

Every turn you choose one place from page 1, walk there, move it to page 2, and write its
neighbours onto page 1. That's it. The five algorithms are just five different rules for
"which place from page 1 do I choose?":

| Algorithm | Which node it takes out next | The waiting list is a... | Everyday version |
|---|---|---|---|
| **BFS** | the one that has been waiting **longest** | FIFO queue (first in, first out) | queue at a bus stop |
| **DFS** | the one that arrived **most recently** | LIFO stack (last in, first out) | stack of plates |
| **UCS** | the one with the **smallest cost so far, g(n)** | priority queue sorted by g | "where have I walked the least to get to?" |
| **Greedy** | the one with the **smallest estimate to goal, h(n)** | priority queue sorted by h | "which looks closest to my friend?" |
| **A\*** | the one with the **smallest f(n) = g(n) + h(n)** | priority queue sorted by f | "walked so far + still to go = shortest total trip?" |

## A1. Vocabulary (use these exact words in answers; they are the marking keywords)

| Word | Meaning |
|---|---|
| **State** | a situation, e.g. "at City 3" |
| **Node** | a state in the search tree, plus how we got there (parent) and g |
| **Expand a node** | take it out of the frontier, apply the goal test, generate its successors (neighbours) |
| **Generate** | create a successor and put it on the frontier |
| **Frontier / queue / open list** | nodes generated but not yet expanded |
| **Explored set / closed list** | nodes already expanded; never expand them again (graph search) |
| **g(n)** | actual path cost from the start to n |
| **h(n)** | heuristic: *estimated* cost from n to the goal (e.g. straight-line distance) |
| **f(n) = g(n) + h(n)** | estimated total cost of the cheapest solution through n |
| **Complete** | always finds a solution if one exists |
| **Optimal (cost-optimal)** | finds the lowest-cost solution |
| **b, d, m** | branching factor, depth of shallowest goal, maximum depth |
| **Uninformed (blind)** | uses no knowledge of where the goal is: BFS, DFS, UCS |
| **Informed (heuristic)** | uses h(n): Greedy, A* |

## A2. Problem formulation: the 4 ingredients (lecture slide 6)

| Ingredient | Question it answers | Romania | 6-city |
|---|---|---|---|
| **State** | where am I? | "at Arad" | "at City 3" |
| **Action** | what can I do? | "Arad -> Zerind" (drive along a road) | "travel to a connected city" |
| **Goal test** | am I done? | "at Bucharest?" | "at City 5?" |
| **Path cost** | what am I minimising? | sum of road distances | sum of edge distances |

## A3. The general loop (write this once at the top of a search answer for marks)

```
1. Put the start node on the frontier (g = 0).
2. Repeat:
   a. If the frontier is empty -> failure.
   b. REMOVE a node n from the frontier using the algorithm's rule (table in A0).
   c. GOAL TEST: if n is the goal -> stop, read the path back through the parents.
   d. Add n to the explored set.
   e. For every neighbour m of n:
        - skip m if it is already explored;
        - otherwise put m on the frontier with parent n
          (for UCS/A*: if m is already on the frontier, keep whichever g is SMALLER).
```

**Reading the path back:** every node remembers who it came from (its parent), written as
`5(6)` = "reached 5 from 6". When you reach the goal, follow parents backwards and reverse.
The lecturer does exactly this on slide 28: *"Just keep a record of the previous nodes when
updating the distance!"*

## A4. Breadth-First Search (BFS)

- **Rule:** expand the **shallowest** unexpanded node. Frontier = **FIFO queue**: new nodes
  join at the **back**, we take from the **front**.
- **"Alphabetic order for queue management"** = when a node has several new neighbours, add
  them in alphabetical (for numbers: ascending) order.
- **Complete:** yes (if b is finite).
- **Optimal:** **only when all step costs are identical** (it minimises the number of
  steps, not the total distance). This is MCQ item 1 of 2025-26.
- **Time and space:** O(b^d). Memory is the problem: it stores the whole frontier.

How to do it on paper:
```
Frontier written left to right. Left end = front (taken next). Right end = back (new go here).
Each step: take the LEFTMOST node, then append its new neighbours on the RIGHT in order.
```

## A5. Depth-First Search (DFS)

- **Rule:** expand the **deepest** unexpanded node. Frontier = **LIFO stack**: the most
  recently added node is taken next.
- **Alphabetic order (lecture slide 17):** the lecturer pushes children in **reverse**
  alphabetical order so that the **alphabetically first child is on top** and is expanded
  first. On the slide: after expanding A the queue is `{CB}`, B is taken next; after B,
  queue is `{CED}`, D is taken next. **The RIGHT end is the top of the stack.**
- **Complete:** no in infinite spaces (can go down forever); yes in finite graphs with an
  explored set.
- **Optimal:** **no**. It returns *a* path, not the cheapest one.
- **Space:** O(b·m), only one branch plus its siblings. **Much lower memory than BFS**
  (MCQ item 2 of 2025-26).

How to do it on paper:
```
Frontier written left to right. RIGHT end = top (taken next).
Each step: take the RIGHTMOST node, then add its new neighbours on the right
in REVERSE alphabetical order (so the smallest ends up rightmost = next).
```

## A6. Uniform-Cost Search (UCS) ⭐

- **Rule:** expand the node with the **lowest path cost so far, g(n)**. Frontier =
  **priority queue ordered by g**.
- **Update rule:** if you find a cheaper way to a node already on the frontier, **replace
  its g and its parent** (slide 22 writes this as `7+10>9`: "keep 9").
- Lecturer: *"It is (almost) the Dijkstra Algorithm!"* (slide 29).
- **Complete:** yes (if every step cost > 0). **Optimal:** **yes, always**.
- Why it's optimal: it expands nodes in increasing order of g, so the first time the goal
  is *taken out* of the frontier, no cheaper path can exist.

**Lecture table format (slides 19-28).** One column per city, one row per round. This is
the format to copy in the exam:

```
Round |  1     2      3      4      5      6
  0   |  0     ∞      ∞      ∞      ∞      ∞
  1   |  -    7(1)   9(1)    ∞      ∞    14(1)      S:{1}
  ...
```

## A7. Greedy Best-First Search

- **Rule:** expand the node with the **smallest h(n)**, ignoring g. Fast, heads straight at
  the goal.
- **Complete:** no (can loop in tree search). **Optimal:** **no**.
- Lecture proof (slide 35): on Romania Greedy returns the route of length **450**, but the
  shortest route is **418**.

## A8. A* Search ⭐⭐

- **Rule:** expand the node with the **smallest f(n) = g(n) + h(n)**.
- Same update rule as UCS (keep the smaller g).
- **A\* with h = 0 everywhere is UCS**, because f = g + 0 = g.
- **A\* = UCS's "cost so far" + Greedy's "estimate to go".**

### Conditions for optimality (slide 43, exam favourite)

**Admissible:** the heuristic never **over**estimates the true cost to the goal.
```
h(n) <= c(n)        c(n) = TRUE cheapest cost from n to the goal
```
Straight-line distance is admissible because no road can be shorter than a straight line.
**A\* needs an admissible heuristic to guarantee the optimal solution** (MCQ item 3).

**Consistent (monotone):** the triangle inequality on every edge.
```
|h(n) - h(n')| <= cost(n, n')        for EVERY edge (n, n')
```
- consistent ⇒ admissible, but admissible ⇏ consistent.
- With a consistent h, f never decreases along a path, so **the first time A\* reaches a
  node it has found the cheapest path to it**, and graph search is optimal.
- With an admissible but inconsistent h, graph search A\* that never re-opens explored nodes
  **can return a non-optimal path** (Seminar Q5 shows this).

**How to check them on a graph (method you write out):**
1. Admissible: for each node, work out the true cheapest cost to the goal c(n), then check
   h(n) <= c(n). One failure = not admissible.
2. Consistent: for **each edge**, check |h(n) − h(n')| <= edge cost. One failure = not
   consistent.

## A9. Summary table (memorise; comparison questions come from here)

| | BFS | DFS | UCS | Greedy | A* |
|---|---|---|---|---|---|
| Chooses by | shallowest (FIFO) | deepest (LIFO) | lowest g | lowest h | lowest g + h |
| Uses edge costs? | no | no | yes | no | yes |
| Uses heuristic? | no | no | no | yes | yes |
| Complete | yes | no (infinite spaces) | yes | no | yes |
| Optimal | only if equal step costs | no | yes | no | yes if h admissible (graph search: consistent) |
| Memory | high, O(b^d) | low, O(bm) | high | high | high |

## A10. Ambiguities in the course material (say these in the exam if relevant)

1. **When is the goal test done?** The lecture's UCS example tests the goal when the node is
   **taken out** (expanded). That is required for UCS and A* to be optimal. For BFS the
   textbook (Russell & Norvig 4th ed.) tests earlier, when the goal is **generated**. In
   every exam question below, **both choices give the same path**; only the number of
   expansions differs. I use "test on expansion" everywhere and state it. **Write one line
   saying which you use.**
2. **DFS and repeated nodes.** I use graph search: don't add a node that is already explored
   or already on the frontier (Russell & Norvig 3rd ed. GRAPH-SEARCH). If you only check the
   explored set, DFS on the 6-city graph gives a different path (shown in B2). Either is
   defensible **if you state your rule**.
3. **The repo's lab result "DFS = 1-6-5" is NOT the exam answer.** It came from the
   `simpleai` library, which takes the *last* generated child first (City 6). The exam says
   "use alphabetic order", which means City 2 first (lecture slide 17 convention).

---

# PART B: PRACTICE ON A TINY GRAPH (my example, do this first)

```
          A
        / | \
     2 /  |  \ 7
      /   |1  \
     S    |    G        edges: S-A 2, S-B 5, A-B 1, A-G 7, B-G 3
      \   |   /         heuristic h: S=5, A=3, B=2, G=0
     5 \  |  / 3
        \ | /
          B
```
Start S, goal G. True answer: S-A-B-G, cost 2 + 1 + 3 = 6.

### B-1. BFS (alphabetic)
| Step | Take out (front) | Goal? | New neighbours added | Frontier after (front ... back) | Explored |
|---|---|---|---|---|---|
| 1 | S | no | A(S), B(S) | A, B | S |
| 2 | A | no | G(A) (S explored, B already waiting) | B, G | S, A |
| 3 | B | no | none (S, A explored; G waiting) | G | S, A, B |
| 4 | G | **yes** | | | |

Path: G ← A ← S, so **S-A-G, cost 2 + 7 = 9. Not optimal**, because BFS finds the fewest
*edges* (2) and ignores the costs.

### B-2. DFS (alphabetic; right end = top)
| Step | Take out (top) | Goal? | Push (reverse alphabetical) | Frontier after (bottom ... top) |
|---|---|---|---|---|
| 1 | S | no | B, A | B, A |
| 2 | A | no | G (B already on frontier) | B, G |
| 3 | G | **yes** | | |

Path **S-A-G, cost 9.** DFS dived down the first branch it saw.

### B-3. UCS
| Step | Take out (lowest g) | Neighbour calculations | Frontier after |
|---|---|---|---|
| 1 | S (g=0) | A = 0+2 = 2; B = 0+5 = 5 | A(2), B(5) |
| 2 | A (2) | B = 2+1 = **3 < 5, update** B's parent to A; G = 2+7 = 9 | B(3), G(9) |
| 3 | B (3) | G = 3+3 = **6 < 9, update** G's parent to B | G(6) |
| 4 | G (6) | **goal** | |

Path G ← B ← A ← S: **S-A-B-G, cost 6. Optimal.** The update at step 2 is the whole trick.

### B-4. Greedy (smallest h)
| Step | Take out (lowest h) | Neighbours | Frontier after |
|---|---|---|---|
| 1 | S | A (h=3), B (h=2) | B(2), A(3) |
| 2 | B (h=2) | G (h=0) | G(0), A(3) |
| 3 | G | goal | |

Path **S-B-G, cost 5 + 3 = 8. Not optimal**: it chose B because B *looks* closest and never
noticed that the 5-cost road to B was expensive.

### B-5. A* (smallest f = g + h)
| Step | Take out | Calculations: f = g + h | Frontier after |
|---|---|---|---|
| 1 | S (f=0+5=5) | A: 2+3 = 5; B: 5+2 = 7 | A(5), B(7) |
| 2 | A (5) | B: g=2+1=3, f=3+2 = **5 < 7, update**; G: g=9, f=9+0=9 | B(5), G(9) |
| 3 | B (5) | G: g=3+3=6, f=6 **< 9, update** | G(6) |
| 4 | G (6) | goal | |

Path **S-A-B-G, cost 6. Optimal**, and the heuristic here is consistent (check every edge:
S-A |5−3|=2≤2, S-B 3≤5, A-B 1≤1, A-G 3≤7, B-G 2≤3).

**What the 5 results teach (write this kind of sentence in a "compare" answer):**
BFS and DFS ignore costs, so they return the path they reach first (cost 9). Greedy ignores
the cost already paid, so it is fooled by a node that looks close (cost 8). UCS and A* both
use the true cost so far, so both return the optimal path (cost 6); A* uses h to point the
search towards the goal, so on large maps it expands fewer nodes than UCS.

---

# PART C: SEMINAR W2 QUESTIONS, FULL ANSWERS

## Seminar Q1. Formulate the 8-puzzle (states, actions, goal test, path cost)

Model answer:
- **States:** an arrangement of the 8 numbered tiles and the blank on the 3×3 board, i.e.
  which tile is in each of the 9 squares. Only 9!/2 = 181,440 arrangements are reachable
  from any start state.
- **Initial state:** any given arrangement.
- **Actions:** move the **blank** Left, Right, Up or Down (thinking of moving the blank is
  simpler than moving tiles). Only moves that stay on the board are allowed, so a state has
  2, 3 or 4 actions.
- **Transition model:** the blank swaps places with the neighbouring tile in that direction.
- **Goal test:** the arrangement equals the given goal arrangement (e.g. 1-8 in order with
  the blank in a corner).
- **Path cost:** each move costs 1, so the path cost is the number of moves.
- (Bonus keyword) admissible heuristics: h1 = number of misplaced tiles; h2 = sum of
  Manhattan distances; h2 dominates h1.
- (Bonus, using the seminar figure: start 7 2 4 / 5 _ 6 / 8 3 1, goal 1 2 3 / 4 5 6 / 7 8 _)
  h1 = 6 (tiles 7, 4, 5, 8, 3, 1 are out of place; 2 and 6 are correct).
  h2 = 2 (tile 7) + 0 (2) + 3 (4) + 1 (5) + 0 (6) + 1 (8) + 3 (3) + 4 (1) = **14**.
  h2 ≥ h1, as expected, because each misplaced tile is at least 1 move away.

## The 6-city graph (used in Seminar Q2, Q3 and 2024-25 Q1)

```
   (6)-------------9-------------(5)  <- GOAL
    | \                            \
    |  \ 2                          \ 6
 14 |   \                            \
    |   (3)-----------11-------------(4)
    |  /   \                         /
    | / 9   \ 10                    / 15
    |/       \                     /
   (1)---7---(2)------------------
   START
```
Edges: **1-2: 7, 1-3: 9, 1-6: 14, 2-3: 10, 2-4: 15, 3-4: 11, 3-6: 2, 4-5: 6, 5-6: 9**

Neighbour list (write this in your rough work first; it stops you missing an edge):

| City | Neighbours (cost) |
|---|---|
| 1 | 2 (7), 3 (9), 6 (14) |
| 2 | 1 (7), 3 (10), 4 (15) |
| 3 | 1 (9), 2 (10), 4 (11), 6 (2) |
| 4 | 2 (15), 3 (11), 5 (6) |
| 5 | 4 (6), 6 (9) |
| 6 | 1 (14), 3 (2), 5 (9) |

## Seminar Q2 (and 2024-25 Q1 parts 1-3). Start 1, goal 5

### Q2(1) Breadth-first search

*Write first:* "BFS expands the shallowest node first using a FIFO queue. Neighbours are
added in ascending order; nodes already explored or already in the queue are not added
again. The goal test is applied when a node is expanded."

| Step | Expand (front) | Goal? | Added to back | Queue after | Explored |
|---|---|---|---|---|---|
| 0 | | | | {1} | {} |
| 1 | 1 | no | 2(1), 3(1), 6(1) | {2, 3, 6} | {1} |
| 2 | 2 | no | 4(2) (1 explored, 3 queued) | {3, 6, 4} | {1, 2} |
| 3 | 3 | no | none (1, 2 explored; 4, 6 queued) | {6, 4} | {1, 2, 3} |
| 4 | 6 | no | 5(6) (1, 3 explored) | {4, 5} | {1, 2, 3, 6} |
| 5 | 4 | no | none (5 already queued) | {5} | {1, 2, 3, 6, 4} |
| 6 | 5 | **yes** | | | |

Search tree:
```
            1
         /  |  \
        2   3   6
        |       |
        4       5  <- goal
```
**Path: 1 → 6 → 5, cost 14 + 9 = 23.**
Explanation: BFS finds the path with the **fewest edges** (2 edges), because it expands
level by level. It ignores edge costs, so this path is **not the cheapest** (UCS finds 20).
(If you goal-test on generation, you stop at step 4 when 5 is generated; same path.)

### Q2(2) Depth-first search

*Write first:* "DFS expands the deepest node first using a LIFO stack. Children are pushed
in reverse ascending order so the smallest-numbered child is on top and expanded first
(lecture convention). Nodes already explored or on the stack are not pushed again."

Stack written bottom → top (right end is taken next):

| Step | Pop (top) | Goal? | Push (reverse order) | Stack after | Explored |
|---|---|---|---|---|---|
| 0 | | | | {1} | {} |
| 1 | 1 | no | 6, 3, 2 | {6, 3, 2} | {1} |
| 2 | 2 | no | 4 (1 explored, 3 on stack) | {6, 3, 4} | {1, 2} |
| 3 | 4 | no | 5 (2 explored, 3 on stack) | {6, 3, 5} | {1, 2, 4} |
| 4 | 5 | **yes** | | | |

```
        1
        |
        2
        |
        4
        |
        5  <- goal
```
**Path: 1 → 2 → 4 → 5, cost 7 + 15 + 6 = 28.**
Explanation: DFS dives down the first (lowest-numbered) branch until it hits the goal or a
dead end. It neither minimises edges nor cost, so the path is **not optimal**.
(Variant: if you only skip *explored* nodes, step 2 pushes 4 and 3, you then go 3 → 4 → 5
and get 1-2-3-4-5, cost 34. State your rule.)

### Q2(3) Uniform-cost search (lecture slides 19-28, same numbers)

*Write first:* "UCS expands the node with the lowest path cost g(n), using a priority queue.
When a cheaper path to a node is found, its cost and parent are updated. The goal test is
applied when a node is expanded, which guarantees the optimal path."

Lecture table format (`d(p)` = cost d, reached from parent p; `–` = already explored):

| Round | Expand | 1 | 2 | 3 | 4 | 5 | 6 | Explored S | Notes |
|---|---|---|---|---|---|---|---|---|---|
| 0 | | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | {} | |
| 1 | 1 (0) | – | 7(1) | 9(1) | ∞ | ∞ | 14(1) | {1} | |
| 2 | 2 (7) | – | – | 9(1) | 22(2) | ∞ | 14(1) | {1,2} | via 2: 3 = 7+10 = 17 > 9, keep 9; 4 = 7+15 = 22 |
| 3 | 3 (9) | – | – | – | **20(3)** | ∞ | **11(3)** | {1,2,3} | 4 = 9+11 = 20 < 22 update; 6 = 9+2 = 11 < 14 update |
| 4 | 6 (11) | – | – | – | 20(3) | **20(6)** | – | {1,2,3,6} | 5 = 11+9 = 20 |
| 5 | 4 or 5 (20, tie) | | | | | | | | if 4 first: 5 via 4 = 20+6 = 26 > 20, keep 20(6) |
| 6 | 5 (20) | | | | | **goal** | | | |

**Path:** 5 came from 6, 6 from 3, 3 from 1 → **1 → 3 → 6 → 5, cost 9 + 2 + 9 = 20.**
Explanation: UCS always extends the cheapest path so far, so the first time the goal is
expanded its cost is the minimum. 20 < 23 (BFS) < 28 (DFS): this shows UCS is **optimal**
while BFS and DFS are not, because they ignore edge costs.
(The tie at 20 between 4 and 5: either order gives the same answer. The lecture slide
expands 5 before 4.)

## Seminar Q3. cost(3,4) = 9 and cost(4,5) = 1

**BFS:** expansion order and path **identical**: 1, 2, 3, 6, 4, 5 → **1-6-5**. Its cost is
still 14 + 9 = 23. Reason: BFS never looks at edge costs, only at the order nodes were
added, and the connections did not change.

**DFS:** expansion order **identical**: 1, 2, 4, 5 → **1-2-4-5**. Same path, but its cost
is now 7 + 15 + 1 = **23**. Reason: DFS also ignores costs.

**UCS: changes.**

| Round | Expand | 2 | 3 | 4 | 5 | 6 | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 1 (0) | 7(1) | 9(1) | ∞ | ∞ | 14(1) | |
| 2 | 2 (7) | – | 9(1) | 22(2) | ∞ | 14(1) | 3 via 2 = 17 > 9 |
| 3 | 3 (9) | – | – | **18(3)** | ∞ | **11(3)** | 4 = 9+9 = 18 < 22; 6 = 9+2 = 11 < 14 |
| 4 | 6 (11) | – | – | 18(3) | 20(6) | – | 5 = 11+9 = 20 |
| 5 | 4 (18) | – | – | – | **19(4)** | – | 5 = 18+1 = 19 < 20, update parent to 4 |
| 6 | 5 (19) | | | | **goal** | | |

**Path 1 → 3 → 4 → 5, cost 9 + 9 + 1 = 19.**

**Would they be different? Why?** (this "why" is where the marks are)
BFS and DFS produce the same search process and the same path, because they choose nodes by
depth/order of insertion, which depends only on the graph's connections, not its costs.
UCS produces a different process and a different, cheaper path, because it chooses by
accumulated cost g(n); changing edge costs changes which path is cheapest. Note also that
round 5 shows why UCS must goal-test on **expansion**: 5 was first reached at cost 20 (round
4), but a cheaper route (19) was found one round later.

## Seminar Q4. Romania, Arad → Bucharest, Greedy and A* (Pitesti h = 98)

Heuristic h = straight-line distance to Bucharest:
Arad 366, Bucharest 0, Craiova 160, Dobreta 242, Fagaras 176, Lugoj 244, Oradea 380,
Pitesti **98**, Rimnicu Vilcea 193, Sibiu 253, Timisoara 329, Zerind 374.

Roads used: Arad-Sibiu 140, Arad-Timisoara 118, Arad-Zerind 75, Sibiu-Oradea 151,
Sibiu-Fagaras 99, Sibiu-Rimnicu Vilcea 80, Fagaras-Bucharest 211, Rimnicu Vilcea-Pitesti 97,
Rimnicu Vilcea-Craiova 146, Pitesti-Bucharest 101, Pitesti-Craiova 138.

### Q4(1) Greedy best-first search: choose the smallest h

| Step | Expand | Successors with h | Frontier after (sorted by h) |
|---|---|---|---|
| 1 | Arad (366) | Sibiu 253, Timisoara 329, Zerind 374 | Sibiu 253, Timisoara 329, Zerind 374 |
| 2 | Sibiu (253) | Fagaras 176, Rimnicu Vilcea 193, Oradea 380 (Arad explored) | Fagaras 176, RV 193, Timisoara 329, Zerind 374, Oradea 380 |
| 3 | Fagaras (176) | Bucharest 0 | **Bucharest 0**, RV 193, ... |
| 4 | Bucharest (0) | **goal** | |

**Path Arad → Sibiu → Fagaras → Bucharest, distance 140 + 99 + 211 = 450.**
Explanation: Greedy only looks at h, so it follows the city that *looks* nearest each time.
It is fast (only 4 expansions) but **not optimal**: it never considers that Fagaras-Bucharest
is a long road (211).

### Q4(2) A* search: choose the smallest f = g + h

| Step | Expand (f) | New / updated nodes: f = g + h | Frontier after (sorted by f) |
|---|---|---|---|
| 1 | Arad (0+366 = 366) | Sibiu 140+253 = **393**; Timisoara 118+329 = 447; Zerind 75+374 = 449 | Sibiu 393, Tim 447, Zer 449 |
| 2 | Sibiu (393), g=140 | Fagaras 239+176 = **415**; RV 220+193 = **413**; Oradea 291+380 = 671 | RV 413, Fag 415, Tim 447, Zer 449, Ora 671 |
| 3 | Rimnicu Vilcea (413), g=220 | Pitesti 317+98 = **415**; Craiova 366+160 = 526 | Fag 415, Pit 415, Tim 447, Zer 449, Cra 526, Ora 671 |
| 4 | Fagaras (415, tie), g=239 | Bucharest 450+0 = **450** | Pit 415, Tim 447, Zer 449, Buch 450, ... |
| 5 | Pitesti (415), g=317 | Bucharest 418+0 = **418 < 450, update** parent to Pitesti; Craiova via Pitesti 455 > 366 keep | **Buch 418**, Tim 447, Zer 449, Cra 526, Ora 671 |
| 6 | Bucharest (418) | **goal** | |

**Path Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest, distance
140 + 80 + 97 + 101 = 418. Optimal.**

Notes to write:
- **The tie at step 4.** With Pitesti = 98, Fagaras and Pitesti both have f = 415. I broke
  the tie alphabetically (Fagaras first). If you expand Pitesti first, Bucharest gets f = 418
  straight away and is then expanded before anything else. **Same path, same cost.** Say
  this in one line. (With the book's 100, Pitesti would be 417 and there would be no tie.)
- Why A* stopped at 418 and not 450: Bucharest was **generated** at 450 in step 4 but not
  **expanded**, because Pitesti (415) was still cheaper. A* only stops when the goal is the
  cheapest node on the frontier.
- Straight-line distance is **admissible** (never longer than a road), so A* is optimal.
- Comparison: Greedy 450 in 4 expansions; A* 418 in 6 expansions. A* does a little more work
  but guarantees the shortest route.

## Seminar Q5. S-G graph: admissible? consistent? does A* reach G optimally first time?

Graph from the seminar sheet (edges in black, h in blue):
```
           A  h=20
       1 /   \ 1
        S     C  h=0 ---20--- G  h=0
       1 \   / 10
           B  h=0
```
Edges: S-A 1, S-B 1, A-C 1, B-C 10, C-G 20. h(A) = 20, h(B) = 0, h(C) = 0, h(G) = 0.
**Ambiguity:** h(S) is not shown in the figure. It doesn't matter for the answer, because S is
only expanded once at the start. Assume h(S) = 0 and say so.

**Step 1: conditions for optimality (the "discuss" part).**
A* is optimal if h is **admissible** (h(n) ≤ true cost to goal for every n); in graph search
with an explored set that is never re-opened, h must also be **consistent**
(|h(n) − h(n')| ≤ cost(n, n') on every edge). Consistency implies admissibility.

**Step 2: admissible?** True cheapest costs to G:

| Node | Cheapest real route to G | True cost c(n) | h(n) | h ≤ c? |
|---|---|---|---|---|
| A | A-C-G | 1 + 20 = 21 | 20 | yes |
| B | B-C-G (or B-S-A-C-G = 1+1+1+20 = 23) | 30 vs 23 → **23** | 0 | yes |
| C | C-G | 20 | 0 | yes |
| G | | 0 | 0 | yes |

**Admissible: yes**, no node overestimates.

**Step 3: consistent?** Check every edge:

| Edge | \|h(n) − h(n')\| | Edge cost | OK? |
|---|---|---|---|
| S-A | \|0 − 20\| = 20 | 1 | **NO** |
| S-B | 0 | 1 | yes |
| A-C | \|20 − 0\| = 20 | 1 | **NO** |
| B-C | 0 | 10 | yes |
| C-G | 0 | 20 | yes |

**Consistent: no.** (A-C alone is enough, and it doesn't depend on the unknown h(S).)
In words: h drops by 20 between A and C, which are only 1 apart; an estimate can't fall faster
than you actually move.

**Step 4: run A\* (graph search, explored nodes not re-opened).**

| Step | Expand (f) | New / updated: f = g + h | Frontier after |
|---|---|---|---|
| 1 | S (g=0) | A: 1+20 = 21; B: 1+0 = 1 | B 1, A 21 |
| 2 | B (1), g=1 | C: 1+10 = 11, f = 11 | C 11, A 21 |
| 3 | C (11), g=11 | **G: 11+20 = 31, f = 31 (G first reached)**; A via C: g=12, f=32 > 21 keep | A 21, G 31 |
| 4 | A (21), g=1 | C via A: g = 2, **but C is already explored, so it is not re-opened** | G 31 |
| 5 | G (31) | goal | |

**Result: S → B → C → G, cost 1 + 10 + 20 = 31. The optimal path is S → A → C → G, cost
1 + 1 + 20 = 22. So the first time A\* reaches G it is NOT on the optimal path.**

**Why:** because h is not consistent. h(A) = 20 made A look expensive (f = 21), so A* explored
C through the expensive route via B first (g = 11) and closed C. When the cheap route to C
(g = 2 via A) was found, C was already closed. With a consistent h this can't happen: the
first time A* expands a node, its g is already the cheapest.

(Extra marks: if the algorithm **re-opens** closed nodes when a cheaper g is found, C is put
back with g = 2, G is updated to 22 and A* returns the optimal S-A-C-G at the moment G is
*expanded*. But G was still first *reached* at 31. That's the point of the question:
admissibility alone is enough for tree search, but graph search without re-opening needs
consistency.)

---

# PART D: PAST-PAPER QUESTIONS, FULL ANSWERS

## 2024-25 Q1 (16 marks). 6-city graph, City 1 → City 5, BFS, DFS, UCS, A*

Parts 1-3 are exactly Seminar Q2 above:
- **BFS:** expansion 1, 2, 3, 6, 4, 5 → **1-6-5, cost 23**
- **DFS:** expansion 1, 2, 4, 5 → **1-2-4-5, cost 28**
- **UCS:** expansion 1, 2, 3, 6, (4), 5 → **1-3-6-5, cost 20**

Copy the tables, not just the answers; the marks are for "details of the node expansion".

### Part 4: A* with h: 1 = 18, 2 = 12, 3 = 5, 4 = 6, 5 = 0, 6 = 9

| Step | Expand (f), g | New / updated nodes: f = g + h | Frontier after (by f) | Explored |
|---|---|---|---|---|
| 0 | | 1: 0+18 = 18 | 1(18) | {} |
| 1 | 1 (18), g=0 | 2: 7+12 = **19**; 3: 9+5 = **14**; 6: 14+9 = **23** | 3(14), 2(19), 6(23) | {1} |
| 2 | 3 (14), g=9 | 2 via 3: g = 19 > 7, keep; 4: 9+11 = 20, f = 20+6 = **26**; 6: g = 9+2 = 11 < 14, **update**, f = 11+9 = **20** | 2(19), 6(20), 4(26) | {1,3} |
| 3 | 2 (19), g=7 | 4 via 2: g = 22 > 20, keep; 3 explored | 6(20), 4(26) | {1,3,2} |
| 4 | 6 (20), g=11 | 5: g = 11+9 = 20, f = 20+0 = **20** | 5(20), 4(26) | {1,3,2,6} |
| 5 | 5 (20) | **goal** | | |

**Path: 5 ← 6 ← 3 ← 1 → 1 → 3 → 6 → 5, cost 20. Optimal (same as UCS).**

What to write after it:
- A* expanded **5 nodes** (1, 3, 2, 6, 5); UCS expanded 6 (also node 4). The heuristic steered
  A* away from City 4, so A* did less work for the same optimal answer.
- **Admissibility check** (true costs to 5: City 1 = 20, 2 = 21, 3 = 11, 4 = 6, 6 = 9):
  18 ≤ 20, 12 ≤ 21, 5 ≤ 11, 6 ≤ 6, 9 ≤ 9. **Admissible**, so A* is guaranteed optimal here.
- (Extra, if you have time) **Not consistent:** edge 1-3 has |18 − 5| = 13 > 9 and edge 3-6 has
  |5 − 9| = 4 > 2. It still found the optimum on this graph, but the guarantee for graph
  search without re-opening needs consistency.

## 2025-26 Q1 (12 marks). Sibiu → Bucharest

Map in the paper (only 5 cities):
```
   Sibiu ----99---- Fagaras
     |                  \
     80                  211
     |                     \
  Rimnicu Vilcea            \
         \                   \
          97                  \
            \                  \
           Pitesti ----101---- Bucharest
```
Edges: Sibiu-Fagaras 99, Sibiu-Rimnicu Vilcea 80, Rimnicu Vilcea-Pitesti 97,
Pitesti-Bucharest 101, Fagaras-Bucharest 211.
h: Bucharest 0, Fagaras **178**, Pitesti 98, Rimnicu Vilcea 193, Sibiu 253.
(**Ambiguity:** the paper uses Fagaras = 178; the textbook has 176. Use the paper's number.
It doesn't change the answer.)

Only two routes exist: via Fagaras = 99 + 211 = **310**; via RV and Pitesti =
80 + 97 + 101 = **278**.

### (1) BFS, alphabetic
| Step | Expand | Goal? | Added | Queue after | Explored |
|---|---|---|---|---|---|
| 1 | Sibiu | no | Fagaras, Rimnicu Vilcea (F < R) | {Fagaras, RV} | {Sibiu} |
| 2 | Fagaras | no | Bucharest | {RV, Bucharest} | {Sibiu, Fagaras} |
| 3 | Rimnicu Vilcea | no | Pitesti | {Bucharest, Pitesti} | {Sibiu, Fagaras, RV} |
| 4 | Bucharest | **yes** | | | |

**Path Sibiu → Fagaras → Bucharest, cost 310.** Fewest edges (2), not cheapest.
(Goal test on generation would stop at step 2; same path.)

### (2) DFS, alphabetic
| Step | Pop | Goal? | Push (reverse alphabetical) | Stack after (top on right) |
|---|---|---|---|---|
| 1 | Sibiu | no | RV, Fagaras | {RV, Fagaras} |
| 2 | Fagaras | no | Bucharest | {RV, Bucharest} |
| 3 | Bucharest | **yes** | | |

**Path Sibiu → Fagaras → Bucharest, cost 310.** DFS dives down the alphabetically first
branch (Fagaras) and happens to hit the goal; not optimal.

### (3) UCS
| Round | Expand | Fagaras | RV | Pitesti | Bucharest | Notes |
|---|---|---|---|---|---|---|
| 1 | Sibiu (0) | 99(S) | 80(S) | ∞ | ∞ | |
| 2 | RV (80) | 99(S) | – | 177(RV) | ∞ | 80 + 97 |
| 3 | Fagaras (99) | – | – | 177(RV) | 310(F) | 99 + 211 |
| 4 | Pitesti (177) | – | – | – | **278(P)** | 177 + 101 = 278 < 310, update |
| 5 | Bucharest (278) | | | | **goal** | |

**Path Sibiu → Rimnicu Vilcea → Pitesti → Bucharest, cost 278. Optimal.**
Key explanation: Bucharest was first reached at 310 in round 3, but UCS did **not** stop,
because 310 was not the cheapest node on the frontier (Pitesti 177 was). It only stops when
the goal is *expanded*.

### (4) A*
| Step | Expand (f), g | New / updated: f = g + h | Frontier after |
|---|---|---|---|
| 1 | Sibiu (0+253 = 253) | Fagaras 99+178 = **277**; RV 80+193 = **273** | RV 273, Fag 277 |
| 2 | RV (273), g=80 | Pitesti 177+98 = **275** | Pit 275, Fag 277 |
| 3 | Pitesti (275), g=177 | Bucharest 278+0 = **278** | Fag 277, Buch 278 |
| 4 | Fagaras (277), g=99 | Bucharest via F: 310 > 278, keep | Buch 278 |
| 5 | Bucharest (278) | **goal** | |

**Path Sibiu → Rimnicu Vilcea → Pitesti → Bucharest, cost 278. Optimal.**
Explanation: the straight-line heuristic is admissible, so A* is optimal. f-values stay very
close to the true cost (273 → 275 → 278), so A* goes almost directly to the answer. Fagaras
is still expanded because its f (277) is just below 278. This shows A* must keep checking
any node whose estimated total could still beat the best path found.

**Summary line for the end of the answer:**
BFS and DFS return the 2-edge route via Fagaras (310) because they ignore distances; UCS and
A* both return the optimal 278 route because they order by true cost (plus an admissible
estimate for A*).

## 2025-26 MCQ items 1-3 (search)

1. **BFS is cost-optimal when: "all action costs are identical."** Because BFS finds the
   fewest-steps path, and fewest steps = lowest cost only if every step costs the same.
   (Trap: "when the state space is a tree": that has nothing to do with costs.)
2. **DFS's main advantage over BFS: "significantly lower memory requirements"** (O(bm) vs
   O(b^d)). (Traps: DFS is *not* complete in infinite spaces and does *not* find the fewest
   steps.)
3. **A* must have: "admissibility, it never overestimates the true cost."**
   (Trap: consistency also guarantees optimality, but the textbook's minimum requirement is
   admissibility; consistency is the stronger condition. The question asks for the property
   that "must" hold, and admissibility is the standard answer.) This is my judgement, not an
   official key.

---

# PART E: EXAM-DAY CHECKLIST FOR A SEARCH QUESTION

1. Copy the graph into a **neighbour list** (City → neighbours with costs). Tick each edge
   as you copy it.
2. For each algorithm, write the **one-line rule** first (FIFO / LIFO / lowest g / lowest f,
   tie-break, goal test on expansion).
3. Draw the table: **Step | Expand | calculations | Frontier after | Explored.**
4. For UCS and A*, write every sum (`9 + 2 = 11 < 14, update`). Examiners give marks for the
   update lines.
5. Read the path back through parents. Write **path + total cost**.
6. Finish with **one sentence of explanation** per algorithm (why this path; optimal or not).
7. If there is an A* part, add one line: "the straight-line distance is admissible because it
   never overestimates the road distance, so A* is optimal."

**Common mistakes (I've seen these in practice sessions):**
- Writing f = h when h = 0. It's **f = g + 0 = g**.
- Stopping UCS/A* when the goal is first **generated**. You stop when it is **taken out**.
- Forgetting to **update** a cheaper g (the 14 → 11 for City 6 is the classic one).
- DFS in the wrong order: alphabetic order means the **smallest** child is expanded first.
- Using the library's lab output (DFS = 1-6-5) in the exam.

---

# PART F: NEW EXAM-STYLE PRACTICE QUESTIONS (try these with the answers covered)

These are written in the same style as the real papers but are **my own questions**, not
from the lecturer. Use them for your mock. Answers are in Part G.

**F1 (12 marks).** For the route planning problem in the 6-city figure, start from **City 4**
and the destination is **City 1**. Apply the following search algorithms to find a path.
Provide details of the node expansion and the found path from the start to the destination.
(1) Breadth-first search (use alphabetic order for queue management)
(2) Depth-first search (use alphabetic order for queue management)
(3) Uniform-cost search

**F2 (10 marks).** For the Romania map, start from Arad with destination Bucharest.
Apply uniform-cost search, showing the node expanded and the frontier at each step, and give
the path found and its total distance. Compare the number of nodes expanded with the A* search
from Seminar Q4 and explain the difference.

**F3 (6 marks).** In the practice graph of Part B, the heuristic for A is changed to
h(A) = 5 (all other values unchanged). Explain whether the heuristic is (1) admissible and
(2) consistent. Does A* still find the optimal path? What does this tell you about the
guarantee?

**F4 (6 marks).** Compare breadth-first search and uniform-cost search in terms of
completeness, optimality and the data structure used. Give one situation where BFS returns
the same answer as UCS.

---

# PART G: ANSWERS TO PART F

## G1. City 4 → City 1

Neighbours of 4: 2 (15), 3 (11), 5 (6).

**BFS** (FIFO, ascending order, goal test on expansion):

| Step | Expand | Added | Queue after | Explored |
|---|---|---|---|---|
| 1 | 4 | 2(4), 3(4), 5(4) | {2, 3, 5} | {4} |
| 2 | 2 | 1(2) (3 already queued) | {3, 5, 1} | {4, 2} |
| 3 | 3 | 6(3) (1, 2 seen) | {5, 1, 6} | {4, 2, 3} |
| 4 | 5 | none (6 queued) | {1, 6} | {4, 2, 3, 5} |
| 5 | 1 | **goal** | | |

**Path 4 → 2 → 1, cost 15 + 7 = 22.** Two edges (fewest), but not the cheapest.

**DFS** (LIFO, smallest child on top):

| Step | Pop | Push (reverse) | Stack after (top on right) |
|---|---|---|---|
| 1 | 4 | 5, 3, 2 | {5, 3, 2} |
| 2 | 2 | 1 (3 already on stack) | {5, 3, 1} |
| 3 | 1 | **goal** | |

**Path 4 → 2 → 1, cost 22.** Same as BFS here by coincidence: City 2 is both the first
child and directly connected to City 1.

**UCS:**

| Round | Expand | 1 | 2 | 3 | 5 | 6 | Notes |
|---|---|---|---|---|---|---|---|
| 1 | 4 (0) | ∞ | 15(4) | 11(4) | 6(4) | ∞ | |
| 2 | 5 (6) | ∞ | 15(4) | 11(4) | – | 15(5) | 6 = 6 + 9 |
| 3 | 3 (11) | 20(3) | 15(4) | – | – | **13(3)** | 1 = 11+9 = 20; 2 via 3 = 21 > 15 keep; 6 = 11+2 = 13 < 15 update |
| 4 | 6 (13) | 20(3) | 15(4) | – | – | – | 1 via 6 = 13+14 = 27 > 20 keep |
| 5 | 2 (15) | 20(3) | – | | | | 1 via 2 = 15+7 = 22 > 20 keep |
| 6 | 1 (20) | **goal** | | | | | |

**Path 4 → 3 → 1, cost 11 + 9 = 20. Optimal.**
Explanation: BFS and DFS both return 22 because they pick by order, not cost. UCS checks the
cheaper routes and finds 20.

## G2. Romania UCS, Arad → Bucharest

| Step | Expand (g) | New / updated | Frontier after (sorted by g) |
|---|---|---|---|
| 1 | Arad (0) | Zerind 75, Timisoara 118, Sibiu 140 | Zer 75, Tim 118, Sib 140 |
| 2 | Zerind (75) | Oradea 75+71 = 146 | Tim 118, Sib 140, Ora 146 |
| 3 | Timisoara (118) | Lugoj 118+111 = 229 | Sib 140, Ora 146, Lug 229 |
| 4 | Sibiu (140) | RV 220, Fagaras 239 (Oradea via Sibiu 291 > 146 keep) | Ora 146, RV 220, Lug 229, Fag 239 |
| 5 | Oradea (146) | none new (Sibiu explored) | RV 220, Lug 229, Fag 239 |
| 6 | Rimnicu Vilcea (220) | Pitesti 317, Craiova 366 | Lug 229, Fag 239, Pit 317, Cra 366 |
| 7 | Lugoj (229) | Mehadia 299 | Fag 239, Meh 299, Pit 317, Cra 366 |
| 8 | Fagaras (239) | Bucharest 239+211 = 450 | Meh 299, Pit 317, Cra 366, Buc 450 |
| 9 | Mehadia (299) | Dobreta 374 | Pit 317, Cra 366, Dob 374, Buc 450 |
| 10 | Pitesti (317) | Bucharest 317+101 = **418 < 450 update**; Craiova via P 455 > 366 keep | Cra 366, Dob 374, Buc 418 |
| 11 | Craiova (366) | Dobreta via C 486 > 374 keep | Dob 374, Buc 418 |
| 12 | Dobreta (374) | none better | Buc 418 |
| 13 | Bucharest (418) | **goal** | |

**Path Arad → Sibiu → Rimnicu Vilcea → Pitesti → Bucharest, 418. Optimal.**
Comparison: UCS expanded **13** nodes; A* (Seminar Q4) expanded **6** for the same answer.
UCS spreads out in every direction by cost (it even expanded Zerind, Timisoara, Lugoj,
Mehadia and Dobreta, which lead away from Bucharest). A* adds h(n), which makes nodes far from
Bucharest look expensive, so it ignores them. Both are optimal; A* is more efficient because
of an informative admissible heuristic.

## G3. h(A) = 5 on the practice graph

- True cost from A to G is A-B-G = 1 + 3 = 4. **h(A) = 5 > 4, so h is NOT admissible.**
- Edge A-B: |5 − 2| = 3 > 1, so **NOT consistent** (any inadmissible h is also inconsistent).
- A*: S expands; A f = 2+5 = 7, B f = 5+2 = 7 (tie, take A alphabetically). Expanding A
  updates B to g = 3, f = 5, and adds G f = 9. B expands: G g = 6, f = 6. G expands: path
  **S-A-B-G, cost 6**, still optimal.
- Lesson: an inadmissible heuristic **removes the guarantee**, but A* can still be lucky on a
  particular graph. "Not guaranteed optimal" does not mean "always wrong".

## G4. BFS vs UCS (model answer)

- **Data structure:** BFS uses a FIFO queue and expands the shallowest node; UCS uses a
  priority queue ordered by path cost g(n) and expands the cheapest node.
- **Completeness:** both are complete (BFS if the branching factor is finite; UCS if every
  step cost is positive).
- **Optimality:** BFS is optimal only in the number of steps, so only cost-optimal when all
  step costs are equal; UCS is always cost-optimal because it expands nodes in order of
  increasing g, so the first time the goal is expanded it has the least cost.
- **Same answer:** when every action has the same cost (e.g. the 8-puzzle, where each move
  costs 1, or a maze with unit steps). Then g(n) = depth × constant, and ordering by g is
  the same as ordering by depth.
- **Cost:** BFS stores O(b^d) nodes; UCS can be more expensive when there are many cheap
  steps, because it explores all paths cheaper than the optimal one.
