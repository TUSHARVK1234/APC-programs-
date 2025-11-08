import numpy as np

arr = np.array([1, 2, 3])
print("Array:", arr)

zeros = np.zeros((2, 3))
print("Zeros:\n", zeros)

ones = np.ones((2, 3))
print("Ones:\n", ones)

range_arr = np.arange(0, 10, 2)
print("Arange:", range_arr)

linspace_arr = np.linspace(0, 1, 5)
print("Linspace:", linspace_arr)

reshaped = np.array([1, 2, 3, 4, 5, 6]).reshape((2, 3))
print("Reshaped:\n", reshaped)

a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])
dot_product = np.dot(a, b)
print("Dot Product:\n", dot_product)

print("Sum:", np.sum(arr))

print("Mean:", np.mean(arr))

print("Standard Deviation:", np.std(arr))

