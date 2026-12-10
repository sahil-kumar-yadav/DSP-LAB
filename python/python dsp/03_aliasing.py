# =====================================================================
# DSP 03: Aliasing
# =====================================================================
# AIM: Show that a frequency above fs/2 appears as a LOWER, false
#      frequency after sampling.
#
# THEORY
#   When fs < 2 f, the frequency f is "folded" back into the range
#   -fs/2 ... +fs/2. The apparent frequency is
#
#         f_alias = f - k * fs        (k = the integer that brings
#                                      f_alias into [-fs/2, fs/2])
#
#   Example: f = 9 Hz, fs = 10 Hz  ->  f_alias = 9 - 10 = -1 Hz,
#   which looks like a 1 Hz wave. Two different signals give the
#   SAME samples.

import numpy as np
import matplotlib.pyplot as plt

fs = 10                                   # sampling frequency (Hz)
f1 = 1                                    # true low frequency
f2 = 9                                    # high frequency, above fs/2 = 5

# ---------------------------------------------------------------------
# 1. Same samples from two different signals
# ---------------------------------------------------------------------
n = np.arange(0, fs + 1)                  # 0 ... 10 (one second)
t = n / fs                                # sampling instants
x1_samples = np.sin(2 * np.pi * f1 * t)
x2_samples = np.sin(2 * np.pi * f2 * t)
print("Samples of 1 Hz sine:", np.round(x1_samples, 3))
print("Samples of 9 Hz sine:", np.round(x2_samples, 3))
print("9 Hz samples equal MINUS the 1 Hz samples?",
      np.allclose(x2_samples, -x1_samples),
      "(9 Hz aliases to -1 Hz, so the wave looks flipped)")

# ---------------------------------------------------------------------
# 2. Plot
# ---------------------------------------------------------------------
t_cont = np.linspace(0, 1, 2000)
plt.figure(figsize=(9, 4))
plt.plot(t_cont, np.sin(2 * np.pi * f1 * t_cont), "b", label="1 Hz")
plt.plot(t_cont, np.sin(2 * np.pi * f2 * t_cont), "g", label="9 Hz")
plt.stem(t, x2_samples, linefmt="r-", markerfmt="ro", basefmt="k-",
         label="samples (fs = 10 Hz)")
plt.title("Aliasing: the 9 Hz wave looks like a 1 Hz wave when fs = 10 Hz")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend(loc="upper right")
plt.grid(True)
plt.tight_layout()

# ---------------------------------------------------------------------
# 3. A function that predicts the alias frequency
# ---------------------------------------------------------------------
def alias_frequency(f, fs):
    """Apparent frequency (in Hz, between -fs/2 and fs/2) after sampling."""
    return f - fs * np.round(f / fs)

print("\n f (Hz)  fs (Hz)  apparent frequency (Hz)")
for f in [1, 3, 5, 6, 9, 11, 14]:
    print(f"{f:6d}  {fs:7d}  {alias_frequency(f, fs):8.1f}")

# ---------------------------------------------------------------------
# 4. Spectrum view: where does the energy appear?
# ---------------------------------------------------------------------
fs2 = 100
t2 = np.arange(0, 1, 1 / fs2)
x = np.sin(2 * np.pi * 70 * t2)           # 70 Hz, but fs/2 = 50 Hz
X = np.abs(np.fft.rfft(x)) / len(x) * 2   # single-sided amplitude
freqs = np.fft.rfftfreq(len(x), 1 / fs2)
peak = freqs[np.argmax(X)]
print(f"\n70 Hz sampled at 100 Hz shows up at {peak:.0f} Hz "
      f"(prediction: {abs(alias_frequency(70, 100)):.0f} Hz)")

plt.figure(figsize=(9, 3.5))
plt.stem(freqs, X)
plt.title("Spectrum of a 70 Hz sine sampled at 100 Hz: peak at 30 Hz")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()

# HOW TO AVOID ALIASING
#   Pass the signal through an anti-aliasing low-pass filter that
#   removes everything above fs/2 BEFORE sampling.
#
# TRY YOURSELF
# 1. Predict the alias of 130 Hz when fs = 100 Hz, then check it.
# 2. Increase fs2 to 200 Hz: does the 70 Hz peak appear at 70 Hz?
