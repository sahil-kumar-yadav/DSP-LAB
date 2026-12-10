# =====================================================================
# Lesson 08: Functions
# =====================================================================
# A function is a named block of code that you can reuse.
# You write it once (DEFINE) and use it many times (CALL).
# You already used functions: print(), len(), sum(), ...
#
# Syntax:
#   def function_name(inputs):
#       ...code...
#       return output

# ---------------------------------------------------------------------
# 1. A function with no input and no output
# ---------------------------------------------------------------------
def say_hello():
    print("Hello from a function!")

say_hello()                  # CALL it by writing its name with ( )
say_hello()                  # call again, as many times as you like

# ---------------------------------------------------------------------
# 2. A function with inputs (called PARAMETERS)
# ---------------------------------------------------------------------
def greet(name):
    print("Hello,", name)

greet("Asha")
greet("Rahul")

# ---------------------------------------------------------------------
# 3. A function that RETURNS a value
# ---------------------------------------------------------------------
def add(a, b):
    result = a + b
    return result            # send the answer back to the caller

total = add(4, 6)
print("4 + 6 =", total)

def circle_area(radius):
    return 3.14159 * radius ** 2

print("Area:", circle_area(2))

# ---------------------------------------------------------------------
# 4. Default values for parameters
# ---------------------------------------------------------------------
def power(base, exponent=2):         # if exponent is not given, use 2
    return base ** exponent

print(power(5))                      # 25
print(power(2, 10))                  # 1024

# ---------------------------------------------------------------------
# 5. Returning more than one value
# ---------------------------------------------------------------------
def min_max(values):
    return min(values), max(values)

lowest, highest = min_max([4, 9, 1, 7])
print("lowest =", lowest, " highest =", highest)

# ---------------------------------------------------------------------
# 6. Variables inside a function are LOCAL
# They exist only while the function runs.
# ---------------------------------------------------------------------
def demo():
    secret = 99
    print("inside:", secret)

demo()
# print(secret)              # ERROR: secret is not known outside

# ---------------------------------------------------------------------
# 7. A DSP-flavoured example: convert frequency to time period
# ---------------------------------------------------------------------
def time_period(frequency_hz):
    return 1 / frequency_hz

print("Period of 50 Hz:", time_period(50), "seconds")

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Write a function is_even(n) that returns True or False.
# 2. Write a function that converts Celsius to Fahrenheit.
