import numpy as np
# Dimensions in Arrays

a = np.array(42)
b = np.array([1, 2, 3, 4, 5])
c = np.array([[1, 2, 3], [4, 5, 6]])
d = np.array([[[1, 2, 3], [4, 5, 6]], [[1, 2, 3], [4, 5, 6]]])

print(a.ndim)
print(b.ndim)
print(c.ndim)
print(d.ndim)
# This code demonstrates how to check the number of dimensions of different NumPy arrays using the ndim attribute.
# Output:
# 0
# 1
# 2
# 3
# Explanation:
# a is a 0-D array (scalar), so a.ndim returns 0.
# b is a 1-D array (vector), so b.ndim returns 1.   
# c is a 2-D array (matrix), so c.ndim returns 2.
# d is a 3-D array (cube), so d.ndim returns 3.
# You can create arrays with as many dimensions as you like, but keep in mind that higher-dimensional arrays can be more complex to work with and visualize.