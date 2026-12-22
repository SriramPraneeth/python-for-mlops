import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

print(rng.integers(1, 100, size=5))
feature1 = rng.normal(loc=50, scale=10, size=1000)
feature2 = rng.uniform(low=0, high=100, size=1000)
feature3 = rng.poisson(lam=5, size=1000)
feature4 = rng.exponential(scale=10, size=1000)
feature5 = rng.binomial(n=10, p=0.7, size=1000)
noise = rng.normal(loc=0, scale=0.5, size=1000)
feature1 = feature1 + noise
feature3 = feature3 + noise
data = {
    "normal": feature1,
    "uniform": feature2,
    "poisson": feature3,
    "exponential": feature4,
    "binomial": feature5
}

df = pd.DataFrame(data)
print(df.head())
print(df.shape)
print(df.describe())

df.to_csv("synthetic_data.csv", index=False)