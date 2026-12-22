import numpy as np


def min_max_normalization(data):
    minimum = np.min(data)
    maximum = np.max(data)
    normalized_data = (data - minimum) / (maximum - minimum)
    return normalized_data

def z_score_standardization(data):
    mean = np.mean(data)
    std = np.std(data)
    z_scores = (data - mean) / std
    return z_scores
data = np.array([
    45000, 50000, 55000, 60000, 65000,
    70000, 75000, 80000, 85000, 90000,
    95000, 100000, 105000, 110000, 115000,
    120000, 125000, 130000, 135000, 300000
])

normalized = min_max_normalization(data)
standardized = z_score_standardization(data)

print(f" Normalized data {normalized}")
print(f"Standardized data {standardized}")