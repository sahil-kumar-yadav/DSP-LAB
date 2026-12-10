# =====================================================================
# DSP 02: Sampling and the Nyquist theorem
# =====================================================================
# AIM: Sample a continuous signal at different rates and see when the
#      samples still describe the signal properly.
#
# THEORY
#   Sampling theorem: a signal with highest frequency f_max can be
#   recovered exactly from its samples only if
#
#         fs > 2 * f_max          (fs = sampling frequency)
#
#   2 * f_max is called the NYQUIST RATE.
#   fs / 2 is called the NYQUIST FREQUENCY (highest frequency a given
#   fs can represent).
#
#   Sampling means taking x[n] = x(n * Ts), where Ts = 1/fs.

import numpy as np
import matplotlib.pyplot as plt

f = 5                                     # signal frequency in Hz
f_max = f
print(f"Signal frequency   : {f} Hz")
print(f"Nyquist rate       : {2 * f_max} Hz")

# "Continuous" signal: so many points that it looks smooth
t_cont = np.linspace(0, 1, 2000)
x_cont = np.sin(2 * np.pi * f * t_cont)

# Three sampling frequencies: well above, a little above, and below Nyquist
rates = [(50, "fs = 50 Hz  (oversampled, fs > 2f)"),
         (12, "fs = 12 Hz  (just above Nyquist rate)"),
         (8,  "fs = 8 Hz   (below Nyquist rate: aliasing)")]

fig, axs = plt.subplots(len(rates), 1, figsize=(9, 9), sharex=True)

for ax, (fs, label) in zip(axs, rates):
    Ts = 1 / fs
    n = np.arange(0, 1, Ts)               # sampling instants 0, Ts, 2Ts...
    x_s = np.sin(2 * np.pi * f * n)       # samples x[n] = x(n Ts)

    ax.plot(t_cont, x_cont, "b", linewidth=0.8, label="x(t)")
    ax.stem(n, x_s, linefmt="r-", markerfmt="ro", basefmt="k-",
            label="samples")
    ax.set_title(label)
    ax.set_ylabel("Amplitude")
    ax.grid(True)
    ax.legend(loc="upper right")
    ok = "YES" if fs > 2 * f_max else "NO"
    print(f"fs = {fs:3d} Hz -> samples per cycle = {fs / f:.1f}, "
          f"Nyquist satisfied? {ok}")

axs[-1].set_xlabel("Time (s)")
plt.tight_layout()
plt.show()

# OBSERVATION
#   fs = 50 Hz : the samples follow the wave closely.
#   fs = 12 Hz : fs > 2f, so reconstruction is possible but needs an
#                ideal interpolator (see program 04).
#   fs = 8 Hz  : fs < 2f, the samples look like a slower wave. The
#                original 5 Hz information is lost (see program 03).
#
# TRY YOURSELF
# 1. Change f to 10 Hz and find the minimum fs from the printed table.
# 2. What happens when fs is exactly 2f? Try fs = 10 for sin(2 pi 5 t)
#    and then for cos(2 pi 5 t).
