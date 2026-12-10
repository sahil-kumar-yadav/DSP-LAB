# =====================================================================
# DSP 09: IIR filter design (Butterworth)
# =====================================================================
# AIM: Design a Butterworth low-pass IIR filter and apply it.
#
# THEORY
#   An IIR filter uses feedback (past outputs):
#       y[n] = sum b[k] x[n-k]  -  sum a[k] y[n-k]
#       H(z) = B(z) / A(z)
#   Butterworth magnitude response (analog prototype):
#       |H(f)|^2 = 1 / (1 + (f/fc)^(2 N))
#   It is maximally flat in the pass band and drops about -3 dB at fc.
#   Compared with FIR: much fewer coefficients for the same sharpness,
#   but non-linear phase and stability must be checked (poles inside
#   the unit circle).
#
# Needs SciPy:   pip install scipy

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000
fc = 100
order = 4

# ---------------------------------------------------------------------
# 1. Design: returns numerator b and denominator a
# ---------------------------------------------------------------------
b, a = signal.butter(order, fc, btype="low", fs=fs)
print("b =", np.round(b, 5))
print("a =", np.round(a, 5))

poles = np.roots(a)
print("Pole magnitudes:", np.round(np.abs(poles), 3))
print("Stable (all poles inside unit circle)?", np.all(np.abs(poles) < 1))

# ---------------------------------------------------------------------
# 2. Frequency response
# ---------------------------------------------------------------------
w, H = signal.freqz(b, a, worN=2048, fs=fs)
mag_db = 20 * np.log10(np.abs(H) + 1e-12)
idx = np.argmin(np.abs(w - fc))
print(f"\nGain at fc = {fc} Hz : {mag_db[idx]:.2f} dB (theory: -3.01 dB)")
print(f"Gain at 300 Hz   : {mag_db[np.argmin(np.abs(w - 300))]:.1f} dB")

# ---------------------------------------------------------------------
# 3. Filter a signal
# ---------------------------------------------------------------------
t = np.arange(0, 0.5, 1 / fs)
wanted = np.sin(2 * np.pi * 30 * t)
x = wanted + 0.7 * np.sin(2 * np.pi * 300 * t)

y = signal.lfilter(b, a, x)                # causal, adds phase delay
y_zero = signal.filtfilt(b, a, x)          # forward + backward: zero phase

# ---------------------------------------------------------------------
# 4. Compare different orders
# ---------------------------------------------------------------------
plt.figure(figsize=(9, 4))
for N in [1, 2, 4, 8]:
    bN, aN = signal.butter(N, fc, fs=fs)
    wN, HN = signal.freqz(bN, aN, worN=2048, fs=fs)
    plt.plot(wN, 20 * np.log10(np.abs(HN) + 1e-12), label=f"order {N}")
plt.axvline(fc, color="k", linestyle="--")
plt.ylim(-80, 5)
plt.title("Butterworth low-pass: higher order = sharper roll-off")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude (dB)")
plt.legend()
plt.grid(True)
plt.tight_layout()

# ---------------------------------------------------------------------
# 5. Main plots
# ---------------------------------------------------------------------
fig, ax = plt.subplots(3, 1, figsize=(9, 10))
ax[0].plot(w, mag_db)
ax[0].axvline(fc, color="r", linestyle="--")
ax[0].set_ylim(-80, 5)
ax[0].set_title(f"Butterworth order {order}, fc = {fc} Hz")
ax[0].set_xlabel("Frequency (Hz)")
ax[0].set_ylabel("Magnitude (dB)")

ax[1].plot(t, x, color="0.7", label="input (30 Hz + 300 Hz)")
ax[1].plot(t, y, "r", label="lfilter (causal)")
ax[1].plot(t, wanted, "b--", label="wanted 30 Hz")
ax[1].set_title("Causal filtering: output is slightly delayed")
ax[1].legend(loc="upper right", fontsize=8)

ax[2].plot(t, wanted, "b--", label="wanted 30 Hz")
ax[2].plot(t, y_zero, "g", label="filtfilt (zero phase)")
ax[2].set_title("Zero-phase filtering: no delay")
ax[2].legend(loc="upper right", fontsize=8)
ax[2].set_xlabel("Time (s)")
for k in (1, 2):
    ax[k].grid(True)
ax[0].grid(True)
plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Design a high-pass filter: signal.butter(4, 100, btype="high", fs=fs)
# 2. Design a band-pass between 80 and 120 Hz:
#    signal.butter(4, [80, 120], btype="band", fs=fs)
