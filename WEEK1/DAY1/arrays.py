import numpy as np


array_1d = np.array([10, 20, 30, 40])

array_2d = np.array([
[1, 2, 3],
[4, 5, 6]
])

array_3d = np.array([
[[1, 2], [3, 4]],
[[5, 6], [7, 8]]
])

print("1D Array:")
print(array_1d)
print("Shape:", array_1d.shape)

print("\n2D Array:")
print(array_2d)
print("Shape:", array_2d.shape)

print("\n3D Array:")
print(array_3d)
print("Shape:", array_3d.shape)