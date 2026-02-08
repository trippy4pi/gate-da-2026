# 🎲 Day 2: Probability & Statistics (GATE DA)

> **Weightage**: ~10-14 Marks | **Key Focus**: Bayes, Normal Dist., CLT

---

## 1. Probability Basics
*   **Axioms**: $0 \le P(E) \le 1$, $P(S)=1$, $P(A \cup B) = P(A) + P(B)$ (Mutually Exclusive).
*   **Conditional Probability**: $P(A|B) = \frac{P(A \cap B)}{P(B)}$.
*   **Independence**: $P(A \cap B) = P(A) \cdot P(B)$.

---

## 2. Bayes' Theorem (Crucial!)
Updating belief based on new evidence.

$$ P(A|B) = \frac{P(B|A) \cdot P(A)}{P(B)} $$

*   **Prior**: $P(A)$ (Initial belief).
*   **Likelihood**: $P(B|A)$ (Chance of evidence given A).
*   **Posterior**: $P(A|B)$ (Updated belief).

---

## 3. Random Variables
### Discrete (Sum $\sum$)
*   **Bernoulli**: 0 or 1. Mean $p$, Var $p(1-p)$.
*   **Binomial**: $n$ trials. Mean $np$, Var $np(1-p)$.
*   **Poisson**: Events in time/space. Mean $\lambda$, Var $\lambda$.
    *   *Tip*: Use Poisson to approximate Binomial when $n \to \infty, p \to 0$.

### Continuous (Integral $\int$)
*   **Uniform**: Constant prob over $[a, b]$. Mean $\frac{a+b}{2}$.
*   **Exponential**: Time between events. Memoryless property! $f(x) = \lambda e^{-\lambda x}$.
*   **Normal (Gaussian)**: Bell curve. Mean $\mu$, Var $\sigma^2$.
    *   **Standard Normal ($Z$)**: $\mu=0, \sigma=1$.
    *   **68-95-99.7 Rule**: 68% data within $1\sigma$, 95% within $2\sigma$.

---

## 4. Central Limit Theorem (CLT)
Usually the answer to "What is the distribution of the sample mean?"
**Statement**: For *any* population with mean $\mu$ and finite variance $\sigma^2$, the distribution of the sample mean ($\bar{X}$) approaches a **Normal Distribution** as sample size $n \to \infty$.

$$ \bar{X} \sim N\left(\mu, \frac{\sigma}{\sqrt{n}}\right) $$

---
### 🧪 Practice Question Tip
**Q**: A coin is tossed 10 times. Prob of getting exact 5 heads?
**Sol**: Binary outcome $\to$ Binomial Distribution ($n=10, p=0.5, k=5$).
$$ P(X=5) = \binom{10}{5} (0.5)^5 (0.5)^5 = \frac{252}{1024} \approx 0.246 $$
