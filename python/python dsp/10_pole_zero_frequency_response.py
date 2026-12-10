# =====================================================================
# DSP 10: System analysis: poles, zeros, frequency response
# =====================================================================
# AIM: Study a discrete-time system from its difference equation.
#
# THEORY
#   Difference equation:   y[n] - 0.9 y[n-1] = x[n] + x[n-1]
#   Transfer function:     H(z) = (1 + z^-1) / (1 - 0.9 z^-1)
#   Zeros: roots of the numerator.   Poles: roots of the denominator.
#   Frequency response:    H(e^{jw}) = H(z) at z = e^{jw}
#                          (walk around the unit circle)
#   Stability (causal system): all poles must lie INSIDE the unit circle.
#   Poles near the circle make peaks, zeros near the circle make dips.

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

b = [1, 1]                                 # numerator   coefficients
a = [1, -0.9]                              # denominator coefficients

# ---------------------------------------------------------------------
# 1. Poles and zeros
# ---------------------------------------------------------------------
zeros = np.roots(b)
poles = np.roots(a)
print("Zeros:", zeros)
print("Poles:", poles)
print("Stable?", np.all(np.abs(poles) < 1))

# ---------------------------------------------------------------------
# 2. Impulse response and step response
# ---------------------------------------------------------------------
N = 40
impulse = np.zeros(N)
impulse[0] = 1
h = signal.lfilter(b, a, impulse)
s = signal.lfilter(b, a, np.ones(N))
print("First 5 impulse-response samples:", np.round(h[:5], 4))
print("h[n] for n >= 1 should be 1.9 * 0.9^(n-1):",
      np.allclose(h[1:], 1.9 * 0.9 ** np.arange(0, N - 1)))

# ---------------------------------------------------------------------
# 3. Frequency response
# ---------------------------------------------------------------------
w, H = signal.freqz(b, a, worN=1024)       # w in rad/sample, 0 ... pi
print(f"\nGain at w = 0  : {abs(H[0]):.2f}  (low-pass: = 2 / 0.1 = 20)")
print(f"Gain at w = pi : {abs(H[-1]):.4f} (zero at z = -1 blocks it)")

# ---------------------------------------------------------------------
# 4. Plots
# ---------------------------------------------------------------------
fig, ax = plt.subplots(2, 2, figsize=(11, 9))

# Pole-zero plot with the unit circle
theta = np.linspace(0, 2 * np.pi, 400)
ax[0, 0].plot(np.cos(theta), np.sin(theta), "k", linewidth=0.8)
ax[0, 0].plot(zeros.real, zeros.imag, "bo", markerfacecolor="none",
              markersize=10, label="zero")
ax[0, 0].plot(poles.real, poles.imag, "rx", markersize=10, label="pole")
ax[0, 0].axhline(0, color="0.5")
ax[0, 0].axvline(0, color="0.5")
ax[0, 0].set_aspect("equal")
ax[0, 0].set_title("Pole-zero plot")
ax[0, 0].set_xlabel("Real")
ax[0, 0].set_ylabel("Imaginary")
ax[0, 0].legend()

ax[0, 1].stem(np.arange(N), h)
ax[0, 1].set_title("Impulse response h[n]")
ax[0, 1].set_xlabel("n")

ax[1, 0].plot(w / np.pi, 20 * np.log10(np.abs(H) + 1e-12))
ax[1, 0].set_title("Magnitude response")
ax[1, 0].set_xlabel("Normalised frequency (x pi rad/sample)")
ax[1, 0].set_ylabel("dB")

ax[1, 1].plot(w / np.pi, np.unwrap(np.angle(H)))
ax[1, 1].set_title("Phase response")
ax[1, 1].set_xlabel("Normalised frequency (x pi rad/sample)")
ax[1, 1].set_ylabel("rad")

for k in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    ax[k].grid(True)
plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Change a to [1, -1.1]. Is the system still stable? Look at h[n].
# 2. Move the zero to z = 1: b = [1, -1]. What kind of filter results?
