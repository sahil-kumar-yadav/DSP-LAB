# =====================================================================
# Lesson 09: NumPy arrays
# =====================================================================
# NumPy is the most important library for scientific work in Python.
# It gives us ARRAYS, which are fast lists of numbers where maths
# works on the WHOLE array at once (no loop needed).
#
# Install once (in a terminal):   pip install numpy
# Then import it. Everyone writes "np" as the short name.

import numpy as np

# ---------------------------------------------------------------------
# 1. Creating arrays
# ---------------------------------------------------------------------
a = np.array([1, 2, 3, 4, 5])
print(a)
print("shape:", a.shape)             # (5,)

zeros = np.zeros(4)                  # [0. 0. 0. 0.]
ones = np.ones(3)                    # [1. 1. 1.]
print(zeros, ones)

r = np.arange(0, 10, 2)              # start, stop (not included), step
print(r)                             # [0 2 4 6 8]

# linspace(start, stop, how_many): evenly spaced points,
# the stop value IS included. Very common for time axes.
t = np.linspace(0, 1, 5)
print(t)                             # [0.   0.25 0.5  0.75 1.  ]

# ---------------------------------------------------------------------
# 2. Maths on whole arrays (this is called vectorisation)
# ---------------------------------------------------------------------
x = np.array([1, 2, 3])
y = np.array([10, 20, 30])
print(x + y)                         # [11 22 33]  element by element
print(x * y)                         # [10 40 90]  element by element
print(x * 2)                         # [2 4 6]
print(x ** 2)                        # [1 4 9]

# Maths functions work on the whole array too
angles = np.array([0, np.pi / 2, np.pi])
print(np.sin(angles))                # [0. 1. 0.] (tiny rounding error)
print(np.round(np.sin(angles), 3))

# ---------------------------------------------------------------------
# 3. Indexing and slicing (same as lists, starts at 0)
# ---------------------------------------------------------------------
v = np.array([5, 10, 15, 20, 25])
print(v[0], v[-1])                   # 5 25
print(v[1:4])                        # [10 15 20]

# Boolean mask: pick elements that satisfy a condition
print(v[v > 12])                     # [15 20 25]

# ---------------------------------------------------------------------
# 4. Useful functions
# ---------------------------------------------------------------------
print("sum :", np.sum(v))
print("mean:", np.mean(v))
print("max :", np.max(v), " at index", np.argmax(v))
print("min :", np.min(v))

# ---------------------------------------------------------------------
# 5. 2-D arrays (matrices)
# ---------------------------------------------------------------------
M = np.array([[1, 2, 3],
              [4, 5, 6]])
print(M)
print("shape:", M.shape)             # (2, 3) -> 2 rows, 3 columns
print(M[0, 1])                       # row 0, column 1 -> 2
print(M[:, 2])                       # all rows, column 2 -> [3 6]
print(M.T)                           # transpose

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
print(A * B)                         # element by element
print(A @ B)                         # real matrix multiplication

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Create the numbers 1 to 20 with np.arange and print the squares.
# 2. Make 100 points from 0 to 2*pi with np.linspace and take cos of them.
