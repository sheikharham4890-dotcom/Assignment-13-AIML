import numpy as np

arr = np.random.randint(1, 51, 20)

matrix = arr.reshape(4, 5)

print("4x5 Matrix:")
print(matrix)

print("\nSum:", np.sum(matrix))
print("Mean:", np.mean(matrix))
print("Standard Deviation:", np.std(matrix))

print("\nMaximum value in each row:")
print(np.max(matrix, axis=1))