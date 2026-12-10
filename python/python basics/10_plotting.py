# =====================================================================
# Lesson 10: Plotting with matplotlib
# =====================================================================
# Plots help you SEE your data. In DSP you will plot signals a lot.
#
# Install once (in a terminal):   pip install matplotlib numpy
#
# "plt" is the usual short name for matplotlib.pyplot.

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# 1. The simplest plot: y against x
# ---------------------------------------------------------------------
x = np.linspace(0, 2 * np.pi, 200)       # 200 points from 0 to 2*pi
y = np.sin(x)

plt.figure()                              # open a new figure
plt.plot(x, y)                            # draw the line
plt.title("Sine wave")                    # title on top
plt.xlabel("x (radians)")                 # label for the x axis
plt.ylabel("sin(x)")                      # label for the y axis
plt.grid(True)                            # show grid lines

# ---------------------------------------------------------------------
# 2. Many curves in one plot, with a legend
# ---------------------------------------------------------------------
plt.figure()
plt.plot(x, np.sin(x), label="sin(x)")
plt.plot(x, np.cos(x), "r--", label="cos(x)")   # "r--" = red dashed line
plt.legend()
plt.title("Sine and cosine")
plt.grid(True)

# ---------------------------------------------------------------------
# 3. Stem plot: used for DISCRETE signals (separate samples)
# ---------------------------------------------------------------------
n = np.arange(0, 11)                      # sample numbers 0..10
xn = n ** 2
plt.figure()
plt.stem(n, xn)
plt.title("Discrete signal x[n] = n^2")
plt.xlabel("n")
plt.ylabel("x[n]")

# ---------------------------------------------------------------------
# 4. Subplots: several small plots in one window
# subplot(rows, columns, position)
# ---------------------------------------------------------------------
plt.figure()
plt.subplot(2, 1, 1)                      # 2 rows, 1 column, first plot
plt.plot(x, np.sin(x))
plt.title("Top: sine")

plt.subplot(2, 1, 2)                      # second plot
plt.plot(x, np.cos(x), "g")
plt.title("Bottom: cosine")

plt.tight_layout()                        # stop titles overlapping

# ---------------------------------------------------------------------
# 5. Show everything
# plt.show() opens the windows. Use plt.savefig("name.png") to save.
# ---------------------------------------------------------------------
plt.show()

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Plot y = x^2 for x from -5 to 5.
# 2. Plot sin(x) and sin(2x) together with a legend.
