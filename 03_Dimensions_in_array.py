import numpy as np
# Dimensions in Arrays
# A dimension in arrays is one level of array depth (nested arrays).
# 1-D arrays have 1 dimension, 2-D arrays have 2 dimensions, etc.
# The number of dimensions is the rank of the array.
# 0-D Arrays
# These arrays have no dimensions, these are the scalars.
arr_0d = np.array(42)
print("0-D Array:")
print(arr_0d)
print("Number of Dimensions:", arr_0d.ndim)  # ndim attribute gives the number of dimensions
print() 

# 1-D Arrays    
# These arrays have 1 dimension, they are the most common and basic arrays.
arr_1d = np.array([1, 2, 3, 4, 5])
print("1-D Array:")
print(arr_1d)
print("Number of Dimensions:", arr_1d.ndim)
print()

# 2-D Arrays
# These arrays have 2 dimensions, they are like a table or a matrix.
arr_2d = np.array([[1, 2, 3], [4, 5, 6]])
print("2-D Array:") 
print(arr_2d)
print("Number of Dimensions:", arr_2d.ndim)
print()

