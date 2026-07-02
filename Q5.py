import numpy as np

arr1 = np.random.rand(10)
arr2 = np.random.randn(3, 3)
arr3 = np.random.randint(10, 51, (4, 5))

print("1) 1D Array of 10 random numbers between 0 and 1:")
print(arr1)

print("\n2) (3x3) matrix of random numbers from standard normal distribution:")
print(arr2)

print("\n3) 2D Array of (4x5) random integers between 10 and 50:")
print(arr3)