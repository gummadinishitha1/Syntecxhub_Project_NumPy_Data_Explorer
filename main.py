import numpy as np

# 1. Array creation
data = np.array([10, 20, 30, 40, 50])

print("Original Array:")
print(data)

# 2. Indexing
print("First element:", data[0])

# 3. Slicing
print("Slice:", data[1:4])

# 4. Mathematical operations
print("Add 5:")
print(data + 5)

# 5. Statistical operations
print("Mean:", np.mean(data))
print("Max:", np.max(data))
print("Min:", np.min(data))

# 6. Reshaping
matrix = data.reshape(5,1)

print("Reshaped:")
print(matrix)

# 7. Save
np.save("mydata.npy", data)

# 8. Load
loaded = np.load("mydata.npy")

print("Loaded:")
print(loaded)