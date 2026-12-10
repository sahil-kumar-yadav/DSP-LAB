# =====================================================================
# Lesson 03: Operators
# =====================================================================
# Operators are symbols that perform an action on values.

a = 17
b = 5

# ---------------------------------------------------------------------
# 1. Arithmetic operators
# ---------------------------------------------------------------------
print("a + b  =", a + b)     # addition        -> 22
print("a - b  =", a - b)     # subtraction     -> 12
print("a * b  =", a * b)     # multiplication  -> 85
print("a / b  =", a / b)     # division        -> 3.4  (always a float)
print("a // b =", a // b)    # floor division  -> 3    (drops the decimals)
print("a % b  =", a % b)     # remainder       -> 2    (17 = 3*5 + 2)
print("a ** b =", a ** b)    # power           -> 17 to the power 5

# Order of operations is the same as maths: brackets, powers, * /, + -
print(2 + 3 * 4)             # 14
print((2 + 3) * 4)           # 20

# ---------------------------------------------------------------------
# 2. Comparison operators  (the answer is always True or False)
# ---------------------------------------------------------------------
print(a == b)                # equal to
print(a != b)                # not equal to
print(a > b)                 # greater than
print(a < b)                 # less than
print(a >= 17)               # greater than or equal to
print(a <= 10)               # less than or equal to
# Careful: = stores a value, == compares two values.

# ---------------------------------------------------------------------
# 3. Logical operators: and, or, not
# ---------------------------------------------------------------------
x = 8
print(x > 5 and x < 10)      # True only if BOTH are true
print(x < 5 or x > 7)        # True if AT LEAST ONE is true
print(not x > 5)             # flips True/False

# ---------------------------------------------------------------------
# 4. Useful math functions come from the math module
# ---------------------------------------------------------------------
import math                  # "import" brings extra tools into your program

print(math.sqrt(16))         # 4.0
print(math.pi)               # 3.141592653589793
print(math.sin(math.pi / 2)) # 1.0   (angles are in RADIANS)
print(math.cos(0))           # 1.0
print(math.exp(1))           # e = 2.718...
print(math.log10(1000))      # 3.0
print(round(3.14159, 2))     # 3.14

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Find the remainder when 100 is divided by 7.
# 2. Check if a number is even using the % operator (n % 2 == 0).
