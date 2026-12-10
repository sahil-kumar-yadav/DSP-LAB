# =====================================================================
# Lesson 04: Input and Output
# =====================================================================
# OUTPUT: showing results using print()
# INPUT : asking the user to type something using input()

# ---------------------------------------------------------------------
# 1. print()
# ---------------------------------------------------------------------
print("Hello, World!")
print("Sum is", 2 + 3)               # items separated by a space
print("A", "B", "C", sep="-")        # sep changes the separator -> A-B-C
print("Loading", end="...")          # end changes what comes at the end
print("done")                        # (normally it is a new line)

# \n is a new line, \t is a tab
print("Line 1\nLine 2")
print("Name\tMarks")

# ---------------------------------------------------------------------
# 2. Formatted output with f-strings
# Put the letter f before the quotes, and put variables inside { }
# ---------------------------------------------------------------------
name = "Sahil"
freq = 50
print(f"Hello {name}, the frequency is {freq} Hz")

# Control the number of decimals with :.2f  (2 digits after the point)
value = 3.14159265
print(f"Pi is about {value:.2f}")        # 3.14
print(f"Pi is about {value:.4f}")        # 3.1416

# Calculations are allowed inside { }
print(f"2 times 7 is {2 * 7}")

# Scientific notation with :e
print(f"{0.000123:.2e}")                 # 1.23e-04

# ---------------------------------------------------------------------
# 3. input()
# input() waits for the user to type something and press Enter.
# IMPORTANT: it ALWAYS gives back TEXT (str). Convert it if you need
# a number, using int() or float().
#
# These lines are commented out so the file runs without stopping.
# Remove the # in front of them to try.
# ---------------------------------------------------------------------
# user_name = input("Enter your name: ")
# print("Welcome", user_name)
#
# radius = float(input("Enter radius: "))
# area = 3.14159 * radius ** 2
# print(f"Area = {area:.2f}")

# Same idea with fixed values so you can see the result right now:
radius = float("2.5")                    # pretend the user typed 2.5
area = 3.14159 * radius ** 2
print(f"Area = {area:.2f}")

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Ask the user for two numbers and print their sum.
# 2. Ask for a temperature in Celsius and print it in Fahrenheit
#    (F = C * 9/5 + 32).
