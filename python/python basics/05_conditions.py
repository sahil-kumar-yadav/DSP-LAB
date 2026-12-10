# =====================================================================
# Lesson 05: Conditions (if / elif / else)
# =====================================================================
# A condition lets your program make DECISIONS.
# It runs some code only when something is True.
#
# VERY IMPORTANT: Python uses INDENTATION (4 spaces) to show which
# lines belong inside the if. There are no curly brackets.

# ---------------------------------------------------------------------
# 1. Simple if
# ---------------------------------------------------------------------
temperature = 35
if temperature > 30:                 # note the colon :
    print("It is hot")               # indented = inside the if
print("This line always runs")        # not indented = outside the if

# ---------------------------------------------------------------------
# 2. if ... else
# ---------------------------------------------------------------------
number = 7
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")

# ---------------------------------------------------------------------
# 3. if ... elif ... else  (many choices; the first True one wins)
# ---------------------------------------------------------------------
marks = 78
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 60:
    grade = "C"
else:
    grade = "F"
print(f"Marks {marks} -> Grade {grade}")

# ---------------------------------------------------------------------
# 4. Combining conditions with and / or / not
# ---------------------------------------------------------------------
x = 12
if x > 10 and x < 20:
    print("x is between 10 and 20")

day = "Sunday"
if day == "Saturday" or day == "Sunday":
    print("Weekend")

# Short form for a range check (Python allows this):
if 10 < x < 20:
    print("Same check, shorter")

# ---------------------------------------------------------------------
# 5. Nested if (an if inside an if)
# ---------------------------------------------------------------------
num = 15
if num > 0:
    if num % 5 == 0:
        print("Positive and divisible by 5")

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Write code that prints "positive", "negative" or "zero" for a number.
# 2. Check whether a year is a leap year.
#    (divisible by 4, but not by 100 unless also by 400)
