# 📐 Day 1: Linear Algebra (GATE DA)

> **Weightage**: ~10-12 Marks | **Key Focus**: SVD, Eigenvalues, Projections

---

## 1. Vector Spaces & Subspaces
*   **Vector Space (V)**: A set closed under Addition and Scalar Multiplication.
*   **Basis**: Minimal set of independent vectors spanning V.
*   **Dimension**: Number of vectors in Basis.
*   **Rank**: Dimension of Column Space = Dimension of Row Space.
*   **Nullity**: Dimension of Null Space ($Ax=0$).
*   **Rank-Nullity Theorem**: $\text{Rank}(A) + \text{Nullity}(A) = n$ (Cols).

---

## 2. Eigenvalues & Eigenvectors
Defined by $Ax = \lambda x$.
*   **$\lambda$**: Eigenvalue (Scale factor).
*   **$x$**: Eigenvector (Direction stays same).

### Properties (GATE Goldmines 🌟)
1.  **Sum of Eigenvalues** = Trace(A) (Sum of diagonal elements).
2.  **Product of Eigenvalues** = Determinant(A).
3.  **Real Symmetric Matrix**: Always has **Real** eigenvalues and **Orthogonal** eigenvectors.
4.  **Invertible Matrix**: All eigenvalues $\neq 0$.

---

## 3. Singular Value Decomposition (SVD)
The "King" of Matrix Factorization in Data Science.
Any matrix $A$ ($m \times n$) can be decomposed as:
$$ A = U \Sigma V^T $$

*   **U**: ($m \times m$) Orthogonal matrix. Columns are **Left Singular Vectors** (Eigenvectors of $AA^T$).
*   **$\Sigma$**: ($m \times n$) Diagonal matrix. Entries $\sigma_i$ are **Singular Values** (Square roots of eigenvalues of $A^T A$).
*   **V**: ($n \times n$) Orthogonal matrix. Columns are **Right Singular Vectors** (Eigenvectors of $A^T A$).

### Application in ML
*   **Dimensionality Reduction**: Keep top $k$ singular values.
*   **PCA**: SVD is the engine behind Principal Component Analysis.
*   **Image Compression**: Approximating matrix with lower rank.

---

## 4. Matrix Decompositions
*   **LU Decomposition**: $A = LU$ (Lower $\times$ Upper). Used for solving linear equations efficiently.
*   **Cholesky Decomposition**: $A = LL^T$ (For Symmetric Positive Definite matrices). Faster/Cheaper than LU.
*   **QR Decomposition**: $A = QR$ (Orthogonal $\times$ Upper Triangular). Used in Least Squares methods.

---
### 🧪 Practice Question Tip
**Q**: If $A$ has eigenvalues 2, 3, 4. What are eigenvalues of $A^2 + I$?
**Sol**:
*   Eigenvalues of $A^2$ are $2^2, 3^2, 4^2 \to 4, 9, 16$.
*   Eigenvalues of $I$ are $1, 1, 1$.
*   Result: $4+1, 9+1, 16+1 \to \mathbf{5, 10, 17}$.
