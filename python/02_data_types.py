# =====================================================================
# Lesson 02: Data types
# =====================================================================
# Every value in Python has a TYPE. The type tells Python what kind of
# data it is and what you can do with it.
# type(value) tells you the type.

# int  : whole numbers (no decimal point)
n = 42
print(n, type(n))

# float: numbers with a decimal point
pi = 3.14159
print(pi, type(pi))

# Scientific notation: 1e3 means 1 x 10^3
f = 2.5e3
print(f)                 # 2500.0

# str  : text (string). Use single or double quotes.
word = "DSP"
sentence = 'Digital Signal Processing'
print(word, type(word))
print(sentence)

# bool : only two values, True or False (capital first letter!)
is_sampled = True
print(is_sampled, type(is_sampled))

# complex: numbers with an imaginary part. Python uses j (not i).
# Very useful in signal processing.
z = 3 + 4j
print(z, type(z))
print("real part      :", z.real)
print("imaginary part :", z.imag)
print("magnitude      :", abs(z))      # sqrt(3^2 + 4^2) = 5.0

# ---------------------------------------------------------------------
# TYPE CONVERSION (changing one type into another)
# ---------------------------------------------------------------------
print(int(3.9))          # 3   (cuts the decimal part, does not round)
print(float(7))          # 7.0
print(str(100))          # "100" (now it is text)
print(int("25") + 5)     # 30  (text "25" turned into number 25)

# Beware: text and numbers are different
print("2" + "3")         # 23   (joins text)
print(2 + 3)             # 5    (adds numbers)

# bool conversion: 0 and empty things are False, everything else True
print(bool(0), bool(5), bool(""), bool("hi"))

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Create a complex number 2 - 5j and print its magnitude.
# 2. Convert the text "3.5" to a float and multiply it by 2.
