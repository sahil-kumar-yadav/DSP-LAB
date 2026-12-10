# =====================================================================
# Lesson 01: Variables
# =====================================================================
# A line that starts with # is a COMMENT. Python ignores it.
# Comments are notes for humans.
#
# How to run this file:
#   Open a terminal in this folder and type:   python 01_variables.py
#   (or press the "Run" button in VS Code / Spyder / Jupyter)
#
# WHAT IS A VARIABLE?
# A variable is a named box that stores a value.
# You create it with the = sign. This is called ASSIGNMENT.
#   name = value
# It does NOT mean "equal" like in maths. It means "store the value
# on the right into the name on the left".

age = 20                 # store the number 20 in the box named age
print(age)               # print() shows a value on the screen

# You can change what is inside the box at any time.
age = 21
print(age)

# A variable can be used in calculations.
a = 5
b = 3
c = a + b
print("a + b =", c)

# Updating a variable using its own old value
count = 10
count = count + 1        # take old count (10), add 1, store back (11)
print("count =", count)
count += 5               # short form of: count = count + 5
print("count =", count)

# Several variables in one line
x, y, z = 1, 2, 3
print(x, y, z)

# Swap two values (Python makes this easy)
x, y = y, x
print("after swap: x =", x, " y =", y)

# ---------------------------------------------------------------------
# RULES FOR VARIABLE NAMES
# ---------------------------------------------------------------------
# 1. Use letters, digits and underscore _ only.
# 2. A name cannot start with a digit:   2cat   is WRONG
# 3. No spaces:                          my name is WRONG, my_name is OK
# 4. Names are case-sensitive: Age and age are DIFFERENT variables.
# 5. Do not use Python keywords (if, for, while, def, ...) as names.
# Good practice: use meaningful names, like sampling_rate, not sr1x.

sampling_rate = 8000     # samples per second
signal_name = "sine"
print(signal_name, "is sampled at", sampling_rate, "Hz")

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Create variables for your name and your age and print them.
# 2. Make two variables length and width, compute the area, print it.
