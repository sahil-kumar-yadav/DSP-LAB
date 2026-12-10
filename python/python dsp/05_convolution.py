# =====================================================================
# DSP 05: Linear convolution
# =====================================================================
# AIM: Find the output of an LTI system for input x[n] and impulse
#      response h[n].
#
# THEORY
#   y[n] = sum over k of  x[k] * h[n - k]
#
#   Steps (graphical method): flip h, slide it over x, multiply
#   overlapping samples, add them up.
#   If x has length L and h has length M, then y has length L + M - 1.
#   Convolution is commutative: x*h = h*x.

import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4])
h = np.array([1, 1, 1])

# ---------------------------------------------------------------------
# 1. Convolution written by hand using the formula (two loops)
# ---------------------------------------------------------------------
L = len(x)
M = len(h)
N = L + M - 1                              # output length
y_manual = np.zeros(N)

for n in range(N):                         # for each output sample
    for k in range(L):                     # sum over input samples
        if 0 <= n - k < M:                 # h[n-k] exists only here
            y_manual[n] += x[k] * h[n - k]

print("x            :", x)
print("h            :", h)
print("y (manual)   :", y_manual)

# ---------------------------------------------------------------------
# 2. Built-in function
# ---------------------------------------------------------------------
y_builtin = np.convolve(x, h)
print("y (np.convolve):", y_builtin)
print("Same result?   :", np.allclose(y_manual, y_builtin))

# ---------------------------------------------------------------------
# 3. Checks
# ---------------------------------------------------------------------
print("Length check   : L + M - 1 =", N, "and len(y) =", len(y_builtin))
print("Commutative    :", np.allclose(np.convolve(x, h), np.convolve(h, x)))
print("Sum rule       : sum(y) =", y_builtin.sum(),
      "= sum(x)*sum(h) =", x.sum() * h.sum())

# ---------------------------------------------------------------------
# 4. A practical example: 5-point moving average smooths noise
# ---------------------------------------------------------------------
np.random.seed(1)
t = np.linspace(0, 1, 200)
clean = np.sin(2 * np.pi * 3 * t)
noisy = clean + 0.4 * np.random.randn(len(t))
h_avg = np.ones(5) / 5                     # moving-average impulse response
smooth = np.convolve(noisy, h_avg, mode="same")   # same length as input

fig, ax = plt.subplots(3, 1, figsize=(9, 9))
ax[0].stem(np.arange(L), x)
ax[0].set_title("x[n]")
ax[1].stem(np.arange(M), h)
ax[1].set_title("h[n]")
ax[2].stem(np.arange(N), y_builtin)
ax[2].set_title("y[n] = x[n] * h[n]")
for a in ax:
    a.grid(True)
    a.set_xlabel("n")
plt.tight_layout()

plt.figure(figsize=(9, 4))
plt.plot(t, noisy, color="0.7", label="noisy")
plt.plot(t, smooth, "r", label="after 5-point moving average")
plt.plot(t, clean, "b--", label="clean")
plt.legend()
plt.grid(True)
plt.title("Convolution as a filter")
plt.xlabel("Time (s)")
plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Convolve x = [1, 2, 3] with h = [0, 1, 0.5] by hand, then check.
# 2. Convolve any signal with the unit impulse [1]. What do you get?
