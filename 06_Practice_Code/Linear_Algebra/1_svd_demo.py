import numpy as np

def explain_svd():
    print("--- Singular Value Decomposition (SVD) Demo ---")
    
    # Create a random matrix
    A = np.array([[1, 2], [3, 4], [5, 6]])
    print(f"Matrix A ({A.shape}):\n{A}\n")
    
    # Perform SVD
    U, S, Vt = np.linalg.svd(A)
    
    print(f"U (Left Singular Vectors, {U.shape}):\n{U}\n")
    print(f"Sigma (Singular Values, {S.shape}):\n{S}\n")
    print(f"V^T (Right Singular Vectors, {Vt.shape}):\n{Vt}\n")
    
    # Reconstruction
    Sigma = np.zeros((A.shape[0], A.shape[1]))
    Sigma[:A.shape[1], :A.shape[1]] = np.diag(S)
    
    B = U @ Sigma @ Vt
    print(f"Reconstructed A from U * Sigma * V^T:\n{B}\n")
    
    # Rank Approximation (Top 1 Singular Value)
    k = 1
    Sigma_k = np.zeros_like(Sigma)
    Sigma_k[:k, :k] = np.diag(S[:k])
    B_k = U @ Sigma_k @ Vt
    print(f"Rank-{k} Approximation:\n{B_k}")

if __name__ == "__main__":
    explain_svd()
