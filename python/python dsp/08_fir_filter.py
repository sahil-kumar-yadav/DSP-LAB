# =====================================================================
# DSP 08: FIR filter design (window method)
# =====================================================================
# AIM: Design a low-pass FIR filter and use it to remove noise.
#
# THEORY
#   An FIR filter has a finite impulse response h[n]:
#       y[n] = sum_{k=0}^{M-1} h[k] x[n-k]
#   Window method: take the ideal low-pass impulse response (a sinc),
#   cut it to M taps and multiply by a window (Hamming, Hann...) to
#   reduce ripples.
#   Properties: always stable, can have exactly linear phase, delay of
#   (M - 1)/2 samples for a symmetric filter.
#
# Needs SciPy:   pip install scipy

import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

fs = 1000                                  # sampling frequency (Hz)
fc = 100                                   # cut-off frequency (Hz)
M = 51                                     # number of taps (odd)

# ---------------------------------------------------------------------
# 1. Design the filter
# ---------------------------------------------------------------------
h = signal.firwin(M, fc, window="hamming", fs=fs)
print("Number of taps         :", len(h))
print("Symmetric (linear phase):", np.allclose(h, h[::-1]))
print("DC gain (sum of taps)  :", round(np.sum(h), 4), "(should be 1)")
print("Delay                  :", (M - 1) // 2, "samples =",
      (M - 1) / 2 / fs * 1000, "ms")

# ---------------------------------------------------------------------
# 2. Frequency response
# ---------------------------------------------------------------------
w, H = signal.freqz(h, worN=2048, fs=fs)   # w is already in Hz
mag_db = 20 * np.log10(np.abs(H) + 1e-12)
phase = np.unwrap(np.angle(H))

idx = np.argmin(np.abs(w - fc))
print(f"Gain at cut-off {fc} Hz   : {mag_db[idx]:.1f} dB (about -6 dB)")
print(f"Gain at 300 Hz          : {mag_db[np.argmin(np.abs(w - 300))]:.1f} dB")

# ---------------------------------------------------------------------
# 3. Filter a noisy signal: 50 Hz wanted, 300 Hz unwanted
# ---------------------------------------------------------------------
t = np.arange(0, 0.5, 1 / fs)
wanted = np.sin(2 * np.pi * 50 * t)
unwanted = 0.7 * np.sin(2 * np.pi * 300 * t)
x = wanted + unwanted
y = signal.lfilter(h, 1.0, x)              # FIR: denominator is just 1

# ---------------------------------------------------------------------
# 4. Plots
# ---------------------------------------------------------------------
fig, ax = plt.subplots(4, 1, figsize=(9, 12))
ax[0].stem(np.arange(M), h)
ax[0].set_title("Impulse response h[n]")
ax[0].set_xlabel("n")

ax[1].plot(w, mag_db)
ax[1].axvline(fc, color="r", linestyle="--")
ax[1].set_ylim(-100, 5)
ax[1].set_title("Magnitude response (dB)")
ax[1].set_xlabel("Frequency (Hz)")

ax[2].plot(w, phase)
ax[2].set_title("Phase response (straight line = linear phase)")
ax[2].set_xlabel("Frequency (Hz)")

ax[3].plot(t, x, color="0.7", label="input (50 Hz + 300 Hz)")
ax[3].plot(t, y, "r", label="filtered output")
ax[3].plot(t, wanted, "b--", label="wanted 50 Hz")
ax[3].legend(loc="upper right", fontsize=8)
ax[3].set_title("Filtering (output is delayed by 25 samples)")
ax[3].set_xlabel("Time (s)")
for a in ax:
    a.grid(True)
plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Increase M to 101. How does the transition band change?
# 2. Make a high-pass filter: signal.firwin(M, fc, pass_zero=False, fs=fs)
# 3. Try window="rectangular" and compare the stop-band attenuation.
