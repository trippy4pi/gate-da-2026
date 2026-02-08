import numpy as np

def gradient_descent_demo():
    print("--- Gradient Descent (Linear Regression) ---")
    
    # Data: y = 2x + 1 (with some noise)
    X = np.array([1, 2, 3, 4, 5])
    y = np.array([3, 5, 7, 9, 11])
    
    # Hyperparameters
    learning_rate = 0.01
    epochs = 1000
    
    # Initial Weights (m, c for y = mx + c)
    m = 0.0
    c = 0.0
    n = len(X)
    
    for i in range(epochs):
        y_pred = m * X + c
        loss = (1/n) * np.sum((y - y_pred)**2)
        
        # Gradients
        dm = -(2/n) * np.sum(X * (y - y_pred))
        dc = -(2/n) * np.sum(y - y_pred)
        
        # Update
        m = m - learning_rate * dm
        c = c - learning_rate * dc
        
        if i % 100 == 0:
            print(f"Epoch {i}: Loss={loss:.4f}, m={m:.4f}, c={c:.4f}")
            
    print(f"\nFinal Result: m={m:.4f}, c={c:.4f} (Target: m=2, c=1)")

if __name__ == "__main__":
    gradient_descent_demo()
