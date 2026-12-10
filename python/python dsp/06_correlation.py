# =====================================================================
# DSP 06: Auto-correlation and cross-correlation
# =====================================================================
# AIM: Measure the similarity between signals and find a time delay.
#
# THEORY
#   Cross-correlation:  r_xy[l] = sum over n of  x[n] * y[n - l]
#   Auto-correlation :  r_xx[l] = same formula with y = x
#
#   l is the LAG (shift). The lag with the largest value tells where
#   the two signals match best.
#   Properties: r_xx is symmetric, and its peak is at l = 0 where it
#   equals the signal energy.
#   Correlation is the same as convolution of x with a FLIPPED y.

import numpy as np
import matplotlib.pyplot as plt

fs = 1000
t = np.arange(0, 0.5, 1 / fs)
N = len(t)
lags = np.arange(-(N - 1), N)              # lag axis for 'full' mode

# ---------------------------------------------------------------------
# 1. Auto-correlation of a noisy sine reveals its period
# ---------------------------------------------------------------------
np.random.seed(2)
f = 20                                     # Hz  -> period = 50 samples
s = np.sin(2 * np.pi * f * t) + 0.5 * np.random.randn(N)
r_ss = np.correlate(s, s, mode="full")

center = N - 1                             # index of lag 0
print("Auto-correlation peak at lag 0 :", lags[np.argmax(r_ss)])
print("Energy of s[n]                 :", round(np.sum(s ** 2), 2))
print("r_ss[0]                        :", round(r_ss[center], 2),
      "(equal to the energy)")
print("Symmetric?                     :", np.allclose(r_ss, r_ss[::-1]))

# Second-highest peak on the positive side gives the period
pos = r_ss[center + 10:center + 100]
period = np.argmax(pos) + 10
print(f"Detected period  : {period} samples = {period / fs * 1000:.0f} ms "
      f"-> {fs / period:.1f} Hz (true: {f} Hz)")

# ---------------------------------------------------------------------
# 2. Cross-correlation finds the delay between two signals
# ---------------------------------------------------------------------
pulse = np.zeros(N)
pulse[50:80] = np.hanning(30)              # a smooth pulse
delay = 120                                # samples
delayed = np.roll(pulse, delay)            # same pulse, 120 samples later
delayed = delayed + 0.05 * np.random.randn(N)   # add a little noise

r_xy = np.correlate(delayed, pulse, mode="full")
est = lags[np.argmax(r_xy)]
print(f"\nTrue delay: {delay} samples, estimated from peak: {est} samples")

# ---------------------------------------------------------------------
# 3. Plots
# ---------------------------------------------------------------------
fig, ax = plt.subplots(4, 1, figsize=(9, 11))
ax[0].plot(t, s)
ax[0].set_title("Noisy sine s[n]")
ax[0].set_xlabel("Time (s)")
ax[1].plot(lags, r_ss)
ax[1].set_title("Auto-correlation of s[n]")
ax[1].set_xlabel("Lag (samples)")
ax[2].plot(pulse, label="original pulse")
ax[2].plot(delayed, label="delayed + noise")
ax[2].legend()
ax[2].set_title("Two signals")
ax[2].set_xlabel("n")
ax[3].plot(lags, r_xy)
ax[3].axvline(est, color="r", linestyle="--")
ax[3].set_title(f"Cross-correlation: peak at lag {est}")
ax[3].set_xlabel("Lag (samples)")
for a in ax:
    a.grid(True)
plt.tight_layout()
plt.show()

# APPLICATIONS: radar/sonar range finding, GPS, detecting a repeating
# pattern in noise, pitch detection in speech.
#
# TRY YOURSELF
# 1. Change delay to 200 and check the estimate.
# 2. Cross-correlate a sine with a cosine of the same frequency. Where
#    is the peak?
