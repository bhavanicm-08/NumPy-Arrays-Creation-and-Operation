# Create 1D arrays
import numpy as np
a = np.array([70, 50, 170, 470])
b = np.array([42, 22, 43, 264])

print("Array a:", a)
print("Array b:", b)

add = a + b
print("Addition:", add)
sub = a - b
print("Subtraction:", sub)
mul = a * b
print("Multiplication:", mul)
div = a / b
print("Division:", div)

#============Create 2D arrays=============
import numpy as np
a = np.array([[11, 21], [31, 41]])
b = np.array([[5, 16], [27, 38]])

print("Matrix A:\n", a)
print("Matrix B:\n", b)

print("Addition:\n", a + b)
print("Subtraction:\n", a - b)
print("Multiplication:\n", a * b)
print("Division:\n", a / b)