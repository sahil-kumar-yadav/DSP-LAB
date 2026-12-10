# =====================================================================
# Lesson 11: Your first signal (putting it all together)
# =====================================================================
# We use variables, functions, arrays and plots to generate and
# plot a sine wave, then add another one and some noise.
#
#   x(t) = A * sin(2 * pi * f * t)
#
#   A  = amplitude (height of the wave)
#   f  = frequency in Hz (cycles per second)
#   t  = time in seconds

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# 1. Choose parameters
# ---------------------------------------------------------------------
A = 2                        # amplitude
f = 5                        # frequency = 5 Hz
fs = 100                     # sampling frequency: 100 samples every second
duration = 1                 # seconds

# ---------------------------------------------------------------------
# 2. Make the time axis
# Time between two samples is 1/fs.
# ---------------------------------------------------------------------
t = np.arange(0, duration, 1 / fs)       # 0, 0.01, 0.02, ... 0.99
print("Number of samples:", len(t))      # 100

# ---------------------------------------------------------------------
# 3. Generate the signal
# ---------------------------------------------------------------------
x = A * np.sin(2 * np.pi * f * t)

# ---------------------------------------------------------------------
# 4. A reusable function that builds a sine wave
# ---------------------------------------------------------------------
def make_sine(amplitude, freq, t):
    return amplitude * np.sin(2 * np.pi * freq * t)

x1 = make_sine(1, 5, t)                  # 5 Hz
x2 = make_sine(0.5, 20, t)               # 20 Hz, smaller
x_sum = x1 + x2                          # signals can simply be added

# ---------------------------------------------------------------------
# 5. Add random noise (np.random.randn gives random numbers around 0)
# ---------------------------------------------------------------------
np.random.seed(0)                        # same random numbers every run
noise = 0.2 * np.random.randn(len(t))
x_noisy = x_sum + noise

# ---------------------------------------------------------------------
# 6. A simple measurement: average power of the signal
# power = mean of x squared
# ---------------------------------------------------------------------
power = np.mean(x ** 2)
print(f"Average power of x(t): {power:.3f}")     # A^2/2 = 2.0

# ---------------------------------------------------------------------
# 7. Plot everything
# ---------------------------------------------------------------------
plt.figure(figsize=(8, 8))

plt.subplot(3, 1, 1)
plt.plot(t, x)
plt.title("5 Hz sine, amplitude 2")
plt.ylabel("x(t)")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, x_sum)
plt.title("5 Hz + 20 Hz")
plt.ylabel("x(t)")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, x_noisy)
plt.title("5 Hz + 20 Hz + noise")
plt.xlabel("Time (s)")
plt.ylabel("x(t)")
plt.grid(True)

plt.tight_layout()
plt.show()

# ---------------------------------------------------------------------
# TRY YOURSELF
# ---------------------------------------------------------------------
# 1. Change fs to 20. What happens to the 20 Hz wave? (Look up
#    "aliasing" and the Nyquist theorem: fs must be more than 2 * f.)
# 2. Generate a cosine wave and compare it with the sine wave.
