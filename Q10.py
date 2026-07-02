import numpy as np

try:
    n = int(input("Enter how many numbers you want to generate: "))

    if n <= 0:
        print("Please enter a positive number.")
    else:
        arr = np.random.randint(10, 101, n)

        print("\nArray:")
        print(arr)

        print("\nMean:", np.mean(arr))
        print("Median:", np.median(arr))
        print("Standard Deviation:", np.std(arr))
        print("Minimum:", np.min(arr))
        print("Maximum:", np.max(arr))

        rows = int(np.sqrt(n))

        while rows > 1:
            if n % rows == 0:
                cols = n // rows
                matrix = arr.reshape(rows, cols)

                print("\n2D Array:")
                print(matrix)

                print("\nRow-wise Sum:")
                print(np.sum(matrix, axis=1))
                break
            rows -= 1
        else:
            print("\nReshaping into a 2D array is not possible.")
except ValueError:
    print("Invalid input. Please enter an integer.")
except Exception as e:
    print("Error:", e)