# =====================================================================
# Lesson 07: Lists, tuples and dictionaries
# =====================================================================
# So far a variable held ONE value. Often we need to store MANY values
# (for example many signal samples). Python gives us containers.

# ---------------------------------------------------------------------
# 1. LIST: an ordered, changeable collection, written in [ ]
# ---------------------------------------------------------------------
marks = [70, 85, 90, 65]
print(marks)
print(len(marks))            # how many items -> 4

# INDEXING: position of an item. Python counts from 0 (not 1!)
print(marks[0])              # first item  -> 70
print(marks[2])              # third item  -> 90
print(marks[-1])             # last item   -> 65

# Change an item
marks[1] = 88
print(marks)

# Add and remove
marks.append(100)            # add at the end
marks.remove(65)             # remove the value 65
print(marks)

# SLICING: list[start:stop]  (stop is NOT included)
nums = [10, 20, 30, 40, 50, 60]
print(nums[1:4])             # [20, 30, 40]
print(nums[:3])              # [10, 20, 30]  from the beginning
print(nums[3:])              # [40, 50, 60]  to the end
print(nums[::2])             # [10, 30, 50]  every 2nd item

# Handy built-in functions
print(sum(nums), min(nums), max(nums))
print(sorted([3, 1, 2]))     # [1, 2, 3]

# Loop through a list with the index
for i in range(len(nums)):
    print(f"index {i} -> {nums[i]}")

# List comprehension: build a list in one line
squares = [k ** 2 for k in range(1, 6)]
print(squares)               # [1, 4, 9, 16, 25]

# ---------------------------------------------------------------------
# 2. TUPLE: like a list but CANNOT be changed, written in ( )
# ---------------------------------------------------------------------
point = (3, 4)
print(point[0], point[1])
# point[0] = 5               # this would give an error

# ---------------------------------------------------------------------
# 3. DICTIONARY: stores key -> value pairs, written in { }
# ---------------------------------------------------------------------
student = {"name": "Ravi", "age": 20, "branch": "ECE"}
print(student["name"])       # look up using the key
student["age"] = 21          # change a value
student["roll"] = 15         # add a new pair
print(student)

for key, value in student.items():
    print(key, "->", value)

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Make a list of 5 numbers and print their average.
# 2. Make a list of the first 10 even numbers using a comprehension.
