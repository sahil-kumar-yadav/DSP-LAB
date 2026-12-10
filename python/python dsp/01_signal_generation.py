# =====================================================================
# DSP 01: Basic signal generation
# =====================================================================
# AIM: Generate and plot the standard discrete-time signals.
#
# THEORY (in short)
#   Unit impulse : delta[n] = 1 for n = 0, else 0
#   Unit step    : u[n]     = 1 for n >= 0, else 0
#   Unit ramp    : r[n]     = n for n >= 0, else 0
#   Exponential  : x[n]     = a^n
#   Sinusoid     : x[n]     = A sin(2*pi*f*n/fs)

import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-5, 11)                    # sample index -5 ... 10

impulse = np.where(n == 0, 1, 0)         # 1 only where n == 0
step = np.where(n >= 0, 1, 0)            # 1 where n >= 0
ramp = np.where(n >= 0, n, 0)            # n where n >= 0
expo = 0.8 ** n[n >= 0]                  # decaying exponential, n >= 0
n_expo = n[n >= 0]

fs = 20                                   # samples per second
f = 2                                     # Hz
n_sin = np.arange(0, 40)
sinus = np.sin(2 * np.pi * f * n_sin / fs)

fig, ax = plt.subplots(3, 2, figsize=(10, 9))
ax = ax.ravel()

ax[0].stem(n, impulse)
ax[0].set_title("Unit impulse  $\\delta[n]$")
ax[1].stem(n, step)
ax[1].set_title("Unit step  $u[n]$")
ax[2].stem(n, ramp)
ax[2].set_title("Unit ramp  $r[n]$")
ax[3].stem(n_expo, expo)
ax[3].set_title("Exponential  $0.8^n$")
ax[4].stem(n_sin, sinus)
ax[4].set_title("Sinusoid, f = 2 Hz, fs = 20 Hz")
ax[5].stem(n_sin, np.cos(2 * np.pi * f * n_sin / fs))
ax[5].set_title("Cosine, f = 2 Hz, fs = 20 Hz")

for a in ax:
    a.set_xlabel("n")
    a.set_ylabel("x[n]")
    a.grid(True)

plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Plot the shifted impulse delta[n-3] and the shifted step u[n+2].
# 2. Generate a square wave using np.sign(np.sin(...)).
