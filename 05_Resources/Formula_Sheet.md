# 🧮 GATE 2026 DA Formula Sheet

## Linear Algebra
*   **Rank-Nullity**: $Rank(A) + Nullity(A) = n$
*   **Eigenvalues**: $\det(A - \lambda I) = 0$
*   **SVD**: $A = U \Sigma V^T$
*   **Projection**: $P = A(A^T A)^{-1} A^T$

## Probability
*   **Bayes**: $P(A|B) = \frac{P(B|A)P(A)}{P(B)}$
*   **Variance**: $E[X^2] - (E[X])^2$
*   **Normal PDF**: $\frac{1}{\sqrt{2\pi\sigma^2}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}$
*   **Binomial**: $\binom{n}{k} p^k (1-p)^{n-k}$

## Machine Learning
*   **Linear Regression**: $J(\theta) = \frac{1}{2m} \sum (h_\theta(x) - y)^2$
*   **Logistic Sigmoid**: $g(z) = \frac{1}{1+e^{-z}}$
*   **Precision**: $\frac{TP}{TP+FP}$
*   **Recall**: $\frac{TP}{TP+FN}$
*   **F1 Score**: $2 \cdot \frac{P \cdot R}{P+R}$

## Calculus
*   **Gradient**: $\nabla f = [\frac{\partial f}{\partial x_1}, \dots, \frac{\partial f}{\partial x_n}]$
*   **Hessian**: Matrix of 2nd derivatives (for optimization).

## Algorithms
*   **Quick Sort**: Average $O(n \log n)$, Worst $O(n^2)$.
*   **Master Theorem**: Compare $n^{\log_b a}$ vs $f(n)$.

## DBMS
*   **Natural Join**: $\pi_{list}(\sigma_{cond}(A \times B))$
*   **BCNF**: LHS of every functional dependency must be a Super Key.
