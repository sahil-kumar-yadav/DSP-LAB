# =====================================================================
# Lesson 06: Loops
# =====================================================================
# A loop repeats a block of code many times, so you do not have to
# write the same line again and again.
# Python has two loops: for and while.
# Again, indentation shows what is inside the loop.

# ---------------------------------------------------------------------
# 1. for loop with range()
# range(5) gives 0, 1, 2, 3, 4   (starts at 0, stops BEFORE 5)
# ---------------------------------------------------------------------
for i in range(5):
    print("i =", i)

# range(start, stop)  -> start is included, stop is NOT
for i in range(1, 6):
    print(i, end=" ")        # 1 2 3 4 5
print()

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i, end=" ")        # 0 2 4 6 8
print()

for i in range(5, 0, -1):    # counting down
    print(i, end=" ")        # 5 4 3 2 1
print()

# ---------------------------------------------------------------------
# 2. Example: sum of numbers 1 to 10
# ---------------------------------------------------------------------
total = 0                    # start with an empty total
for i in range(1, 11):
    total = total + i        # add each number
print("Sum 1..10 =", total)  # 55

# ---------------------------------------------------------------------
# 3. Looping over a list
# ---------------------------------------------------------------------
fruits = ["apple", "banana", "mango"]
for fruit in fruits:
    print("I like", fruit)

# ---------------------------------------------------------------------
# 4. while loop: repeats AS LONG AS a condition is True
# ---------------------------------------------------------------------
n = 1
while n <= 5:
    print("n =", n)
    n = n + 1                # without this, the loop never ends!

# ---------------------------------------------------------------------
# 5. break and continue
# ---------------------------------------------------------------------
for i in range(1, 10):
    if i == 5:
        break                # stop the whole loop
    print("break demo:", i)

for i in range(1, 6):
    if i == 3:
        continue             # skip only this round
    print("continue demo:", i)

# ---------------------------------------------------------------------
# 6. Nested loops: multiplication table
# ---------------------------------------------------------------------
for row in range(1, 4):
    for col in range(1, 4):
        print(row * col, end="\t")
    print()                  # new line after each row

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Print the table of 7 up to 7 x 10.
# 2. Compute 5! (factorial) = 5 x 4 x 3 x 2 x 1 using a loop.
