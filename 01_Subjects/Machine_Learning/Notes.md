# 🤖 Day 3: Machine Learning (GATE DA)

> **Weightage**: ~11-12 Marks | **Key Focus**: SVM, PCA, Clustering

---

## 1. Supervised Learning
Training with Labeled Data ($X, Y$).
*   **Regression**: Predict continuous value (House Price).
    *   **Linear Regression**: Minimize Mean Squared Error (MSE).
    *   **Ridge/Lasso**: Regularization to prevent Overfitting.
*   **Classification**: Predict category (Spam/Not Spam).
    *   **Logistic Regression**: Uses Sigmoid function $\sigma(z) = \frac{1}{1+e^{-z}}$.
    *   **Naive Bayes**: Based on Bayes Theorem. Assumes feature independence.
    *   **Decision Trees**: Splits data based on Information Gain / Gini Impurity.

### Support Vector Machines (SVM)
*   **Goal**: Find Hyperplane maximizing Margin.
*   **Support Vectors**: Points closest to the boundary.
*   **Kernel Trick**: Projects data to higher dimensions to separate non-linear data.

---

## 2. Unsupervised Learning
Finding patterns in Unlabeled Data ($X$).
*   **Clustering**: Grouping similar points.
    *   **K-Means**: Iteratively assigns points to nearest centroid. Sensitive to initialization.
    *   **Hierarchical**: Top-down (Divisive) or Bottom-up (Agglomerative). Dendrograms.
*   **Dimensionality Reduction**:
    *   **PCA (Principal Component Analysis)**: Projects data onto directions of maximum variance. Uses Eigenvectors of Covariance Matrix.

---

## 3. Model Evaluation
*   **Bias-Variance Tradeoff**:
    *   **High Bias**: Underfitting (Too simple).
    *   **High Variance**: Overfitting (Too complex, memorizes noise).
    *   **Goal**: Balance both for low Generalization Error.
*   **Metrics**:
    *   **Precision**: TP / (TP + FP)
    *   **Recall**: TP / (TP + FN)
    *   **F1-Score**: Harmonic Mean of Precision & Recall.

---
### 🧪 Practice Question Tip
**Q**: Which method handles Multicollinearity best?
**Sol**: **PCA** or **Ridge Regression**. PCA removes correlation by creating orthogonal components. Ridge penalizes large weights associated with correlated features.
