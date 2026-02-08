import numpy as np
import matplotlib.pyplot as plt

def simulate_clt(n_samples=1000, sample_size=30):
    print(f"--- Central Limit Theorem Simulation (n={sample_size}) ---")
    
    # Population: Uniform Distribution (Calculated Mean = 0.5)
    population_data = np.random.uniform(0, 1, 10000)
    print(f"Population Mean: {np.mean(population_data):.4f}")
    
    # Sampling Distribution of the Mean
    sample_means = []
    for _ in range(n_samples):
        sample = np.random.choice(population_data, sample_size)
        sample_means.append(np.mean(sample))
        
    print(f"Mean of Sample Means: {np.mean(sample_means):.4f} (Should be close to Population Mean)")
    print(f"Std Dev of Sample Means: {np.std(sample_means):.4f} (Should be close to Sigma/sqrt(n))")
    
    # Note: To visualize, one would normally use plt.hist(sample_means)
    print("\n[Concept]: Even though population was Uniform, the distribution of Sample Means approaches Normal.")

if __name__ == "__main__":
    simulate_clt()
