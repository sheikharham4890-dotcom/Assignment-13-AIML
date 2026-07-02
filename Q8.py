import numpy as np

arr = np.random.randint(1, 100, (4, 4))

print("Matrix of random integers between 1 and 100:")
print(arr)

print("\nShape:", arr.shape)
print("Dimension (ndim):", arr.ndim)
print("Total number of elements (size):", arr.size)
print("Data type (dtype):", arr.dtype)
print("Minimum value:", arr.min())
print("Maximum value:", arr.max())