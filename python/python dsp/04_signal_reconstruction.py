# =====================================================================
# DSP 04: Signal reconstruction from samples
# =====================================================================
# AIM: Rebuild a continuous signal from its samples using
#      (a) ideal sinc interpolation, and
#      (b) zero-order hold (staircase).
#
# THEORY
#   If fs > 2 f_max, the signal can be rebuilt EXACTLY by
#   the Whittaker-Shannon interpolation formula:
#
#       x_r(t) = sum over n of  x[n] * sinc( (t - n*Ts) / Ts )
#
#   where sinc(u) = sin(pi u) / (pi u)   (np.sinc uses this definition).
#   Each sample puts a sinc "bump" at its own instant; the bumps add up
#   to the original wave. This equals ideal low-pass filtering the
#   impulse train.
#
#   Zero-order hold (ZOH) simply holds each sample value until the
#   next one. It is simple (a real DAC does this) but gives steps.

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# 1. Original signal: two sines, f_max = 7 Hz
# ---------------------------------------------------------------------
def x_of_t(t):
    return np.sin(2 * np.pi * 3 * t) + 0.5 * np.cos(2 * np.pi * 7 * t)

f_max = 7
duration = 2
t = np.linspace(0, duration, 4000)        # dense time axis
x_true = x_of_t(t)

# ---------------------------------------------------------------------
# 2. Sampling
# ---------------------------------------------------------------------
def reconstruct_sinc(samples, n, Ts, t):
    """Sinc interpolation: sum of shifted sinc functions."""
    # matrix of size (len(t), len(n)); each column is one sinc bump
    bumps = np.sinc((t[:, None] - n[None, :] * Ts) / Ts)
    return bumps @ samples

def reconstruct_zoh(samples, Ts, t):
    """Zero-order hold: use the most recent sample."""
    idx = np.floor(t / Ts).astype(int)
    idx = np.clip(idx, 0, len(samples) - 1)
    return samples[idx]

fig, axs = plt.subplots(3, 1, figsize=(10, 10))

for row, fs in enumerate([40, 16, 10]):
    Ts = 1 / fs
    n = np.arange(0, int(duration * fs))
    x_n = x_of_t(n * Ts)                  # the samples

    x_sinc = reconstruct_sinc(x_n, n, Ts, t)
    x_zoh = reconstruct_zoh(x_n, Ts, t)

    # Error, ignoring the first and last second (edge effects, because
    # the ideal formula needs infinitely many samples)
    mid = (t > 0.5) & (t < duration - 0.5)
    err_sinc = np.sqrt(np.mean((x_true[mid] - x_sinc[mid]) ** 2))
    err_zoh = np.sqrt(np.mean((x_true[mid] - x_zoh[mid]) ** 2))
    status = "fs > 2 f_max" if fs > 2 * f_max else "fs < 2 f_max"
    print(f"fs = {fs:2d} Hz ({status}):  RMS error  sinc = {err_sinc:.4f}"
          f"   ZOH = {err_zoh:.4f}")

    ax = axs[row]
    ax.plot(t, x_true, "b", linewidth=1.2, label="original")
    ax.plot(t, x_sinc, "g--", linewidth=1.2, label="sinc reconstruction")
    ax.plot(t, x_zoh, "m", linewidth=0.7, alpha=0.7, label="zero-order hold")
    ax.stem(n * Ts, x_n, linefmt="r-", markerfmt="ro", basefmt="k-",
            label="samples")
    ax.set_title(f"fs = {fs} Hz ({status})")
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend(loc="upper right", fontsize=8)

axs[-1].set_xlabel("Time (s)")
plt.tight_layout()
plt.show()

# OBSERVATION
#   fs = 40 Hz : sinc reconstruction matches the original almost
#                exactly. ZOH is blocky.
#   fs = 16 Hz : fs > 2*7 = 14, so exact reconstruction is still
#                possible in theory, but with few samples per cycle and
#                a finite record the error is bigger.
#   fs = 10 Hz : fs < 14, the 7 Hz component aliases to 3 Hz, so the
#                reconstruction is WRONG even with the ideal formula.
#
# TRY YOURSELF
# 1. Try fs = 15 and fs = 14. What do you see right at the Nyquist rate?
# 2. Increase duration to 6 s and see how the sinc error shrinks.
