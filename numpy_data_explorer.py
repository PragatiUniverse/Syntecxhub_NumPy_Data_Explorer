import numpy as np

# Array creation
arr = np.array([1, 2, 3, 4, 5])
matrix = np.arange(1, 10).reshape(3, 3)

# Indexing and slicing
print("First element:", arr[0])
print("Slice:", arr[1:4])

# Mathematical operations
print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Max:", np.max(arr))

# Axis-wise operations
print("Column-wise sum:", np.sum(matrix, axis=0))
print("Row-wise sum:", np.sum(matrix, axis=1))

# Reshaping and broadcasting
reshaped = arr.reshape(5, 1)
broadcasted = reshaped + 10
print("Broadcasted array:\n", broadcasted)

# Save and load
np.save("saved_array.npy", arr)
loaded = np.load("saved_array.npy")
print("Loaded array:", loaded)
