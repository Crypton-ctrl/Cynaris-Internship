import numpy as np

A = np.array([[1, 2, 3], [4, 5, 6]])
B = np.array([10, 20, 30])

print("Broadcasting:")
print(A + B)

numbers = np.array([1, 2, 3, 4, 5])

print("\nVectorisation:")
print(numbers * 2)

M1 = np.array([[1, 2], [3, 4]])
M2 = np.array([[5, 6], [7, 8]])

print("\nMatrix multiplication:")
print(M1 @ M2)
