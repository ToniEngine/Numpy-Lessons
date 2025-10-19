import numpy as np
# NumPy Array Indexing

# Indexing in NumPy arrays is similar to indexing in Python lists, but with some additional features.
# You can access elements of a NumPy array using square brackets [] and the index of the element you want to access.
# NumPy uses zero-based indexing, which means the first element has an index of 0, the second element has an index of 1, and so on.

# 1-D Array Indexing
arr_1d = np.array([10, 20, 30, 40, 50])
print("1-D Array:", arr_1d) 
print("Element at index 0:", arr_1d[0])  # Accessing the first element
print("Element at index 2:", arr_1d[2])  # Accessing the third element
print("Element at index -1 (last element):", arr_1d[-1])  # Accessing the last element
print()

# 2-D Array Indexing
arr_2d = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("2-D Array:\n", arr_2d)
print("Element at row 0, column 1:", arr_2d[0, 1])  # Accessing element at first row, second column
print("Element at row 2, column 2:", arr_2d[2, 2])  # Accessing element at third row, third column
print("Element at row 1, column 0:", arr_2d[1, 0])  # Accessing element at second row, first column