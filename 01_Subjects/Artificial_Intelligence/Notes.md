# 🧠 Day 4: Artificial Intelligence (GATE DA)

> **Weightage**: ~8-10 Marks | **Key Focus**: Search (A*), Minimax

---

## 1. Search Algorithms
Finding a path from Start to Goal.
*   **Uninformed (Blind)**:
    *   **BFS (Breadth-First)**: Explores level by level. Optimal for shortest path (unweighted). Queue ($FIFO$).
    *   **DFS (Depth-First)**: Explores deep as possible. Not optimal. Stack ($LIFO$).
*   **Informed (Heuristic)**:
    *   **A* Search**: Uses $f(n) = g(n) + h(n)$.
        *   $g(n)$: Cost so far.
        *   $h(n)$: Estimated cost to goal (Heuristic).
        *   **Optimal?** Yes, IF $h(n)$ is **Admissible** (never overestimates).

---

## 2. Adversarial Search (Games)
*   **Minimax Algorithm**: For 2-player zero-sum games (Chess, Tic-Tac-Toe).
    *   **MAX**: Tries to maximize score.
    *   **MIN**: Tries to minimize MAX's score.
*   **Alpha-Beta Pruning**: Optimization.
    *   **$\alpha$**: Best choice for MAX found so far.
    *   **$\beta$**: Best choice for MIN found so far.
    *   **Prune if**: $\alpha \ge \beta$.

---

## 3. Logic & Reasoning
*   **Propositional Logic**: Boolean logic ($P \land Q \to R$).
    *   **Satisfiable**: True for at least one model.
    *   **Valid (Tautology)**: True for ALL models.
*   **Predicate Logic (First-Order)**: Adds Quantifiers ($\forall$ For all, $\exists$ Exists).
    *   Example: $\forall x (Human(x) \to Mortal(x))$.

---
### 🧪 Practice Question Tip
**Q**: In A* search, if $h(n)$ overestimates the cost, is it optimal?
**Sol**: **No**. For A* to guarantee optimality, the heuristic $h(n)$ must be **Admissible** ($h(n) \le \text{true cost}$) and **Consistent**.
