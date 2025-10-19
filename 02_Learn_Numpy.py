import numpy as np
# Create a NumPy array
# NumPy is used to work with arrays. The array object in NumPy is called ndarray.
# We can create a NumPy ndarray object by using the array() function.

# Create a 1D NumPy array
arr = np.array([1, 2, 3, 4, 5])
print(arr)



# Create a 2D NumPy array
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print(arr_2d)



# Use a tuple to create a NumPy array: 
arr_tuple = np.array((1, 2, 3, 4, 5))
print(arr_tuple)
print(type(arr_tuple))

# Perform basic operations
print("Array Sum:", np.sum(arr))
print("Array Mean:", np.mean(arr))
print("Array Standard Deviation:", np.std(arr)) 

# Print the type of the array
print("Type of arr:", type(arr))
# type(): This built-in Python function tells us the type of the object passed to it. 
# Like in above code it shows that arr is numpy.ndarray type.
 

