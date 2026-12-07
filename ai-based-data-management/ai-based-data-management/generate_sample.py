"""Create a messy sample dataset (missing values, duplicates, outliers)."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(0)
n = 200
df = pd.DataFrame({
    "Customer ID": range(1, n + 1),
    "Age": rng.integers(18, 70, n).astype(float),
    "Annual Income": rng.normal(50000, 12000, n).round(0),
    "Spending Score": rng.integers(1, 100, n).astype(float),
    "City": rng.choice(["Hyderabad", "Mumbai", "Delhi", "Chennai"], n),
})
df.loc[rng.choice(n, 15, replace=False), "Age"] = np.nan
df.loc[rng.choice(n, 12, replace=False), "Annual Income"] = np.nan
df.loc[rng.choice(n, 8, replace=False), "City"] = None
df.loc[[5, 50, 120], "Annual Income"] = [450000, 520000, -30000]   # outliers
df = pd.concat([df, df.sample(10, random_state=1)], ignore_index=True)  # duplicates
df.to_csv("data/sample_data.csv", index=False)
print("Created data/sample_data.csv", df.shape)
