import numpy as np
import pandas as pd

df = pd.read_csv("iris.csv")

print("First five rows:")
print(df.head())

numeric_data = df.select_dtypes(include=np.number)

data = numeric_data.to_numpy()

mean = np.mean(data, axis=0)

std = np.std(data, axis=0)

correlation = np.corrcoef(data, rowvar=False)

print("\nMean:")
print(mean)

print("\nStandard Deviation:")
print(std)

print("\nCorrelation Matrix:")
print(correlation)