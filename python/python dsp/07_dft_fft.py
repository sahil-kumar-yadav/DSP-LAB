# =====================================================================
# DSP 07: DFT and FFT
# =====================================================================
# AIM: Compute the frequency content of a signal.
#
# THEORY
#   DFT of N samples:   X[k] = sum_{n=0}^{N-1} x[n] e^{-j 2 pi k n / N}
#   Inverse DFT:        x[n] = (1/N) sum_{k=0}^{N-1} X[k] e^{+j 2 pi k n / N}
#
#   Bin k corresponds to the frequency  f_k = k * fs / N.
#   Frequency resolution = fs / N.
#   The FFT is just a FAST way to compute the DFT:
#   N^2 operations for the DFT, about N log2(N) for the FFT.
#   Parseval:  sum |x[n]|^2 = (1/N) sum |X[k]|^2

import time
import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------
# 1. DFT written from the definition
# ---------------------------------------------------------------------
def dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-1j * 2 * np.pi * k * n / N)
    return X

# Tiny example you can verify by hand: x = [1, 2, 3, 4]
x_small = np.array([1, 2, 3, 4])
print("DFT manual :", np.round(dft(x_small), 3))
print("np.fft.fft :", np.round(np.fft.fft(x_small), 3))
# By hand: X[0] = 10,  X[1] = -2+2j,  X[2] = -2,  X[3] = -2-2j

# ---------------------------------------------------------------------
# 2. Two-tone signal: 10 Hz (amplitude 1) + 25 Hz (amplitude 0.5)
# ---------------------------------------------------------------------
fs = 100
N = 100
n = np.arange(N)
t = n / fs
x = 1.0 * np.sin(2 * np.pi * 10 * t) + 0.5 * np.sin(2 * np.pi * 25 * t)

X_manual = dft(x)
X_fft = np.fft.fft(x)
print("\nManual DFT equals FFT?    ", np.allclose(X_manual, X_fft))

# Inverse transform brings the signal back
x_back = np.fft.ifft(X_fft).real
print("Inverse FFT recovers x?   ", np.allclose(x, x_back))

# Parseval's theorem
e_time = np.sum(np.abs(x) ** 2)
e_freq = np.sum(np.abs(X_fft) ** 2) / N
print(f"Parseval: time energy = {e_time:.4f}, freq energy = {e_freq:.4f}")

# ---------------------------------------------------------------------
# 3. Speed comparison
# ---------------------------------------------------------------------
x_big = np.random.randn(512)
t0 = time.time(); dft(x_big); t_dft = time.time() - t0
t0 = time.time(); np.fft.fft(x_big); t_fft = time.time() - t0
print(f"\nN = 512: DFT loop {t_dft:.3f} s, FFT {t_fft:.6f} s")

# ---------------------------------------------------------------------
# 4. Spectrum plots
#    Divide by N to get amplitude, multiply by 2 for the single-sided
#    spectrum (positive frequencies only).
# ---------------------------------------------------------------------
freqs = np.arange(N) * fs / N
mag = np.abs(X_fft) / N
mag_single = 2 * mag[:N // 2]
f_single = freqs[:N // 2]

for f0, a0 in zip(f_single, mag_single):
    if a0 > 0.1:
        print(f"Peak at {f0:.0f} Hz, amplitude {a0:.2f}")

fig, ax = plt.subplots(3, 1, figsize=(9, 10))
ax[0].plot(t, x)
ax[0].set_title("x(t) = sin(2 pi 10 t) + 0.5 sin(2 pi 25 t)")
ax[0].set_xlabel("Time (s)")
ax[1].stem(freqs, mag)
ax[1].set_title("Two-sided magnitude spectrum |X[k]| / N")
ax[1].set_xlabel("Frequency (Hz)")
ax[2].stem(f_single, mag_single)
ax[2].set_title("Single-sided amplitude spectrum")
ax[2].set_xlabel("Frequency (Hz)")
for a in ax:
    a.grid(True)
plt.tight_layout()

# ---------------------------------------------------------------------
# 5. Spectral leakage: frequency NOT on a bin (10.5 Hz, N = 100)
# ---------------------------------------------------------------------
x_leak = np.sin(2 * np.pi * 10.5 * t)
mag_leak = 2 * np.abs(np.fft.fft(x_leak))[:N // 2] / N
mag_win = 2 * np.abs(np.fft.fft(x_leak * np.hanning(N)))[:N // 2] / N
mag_win = mag_win / np.max(mag_win) * np.max(mag_leak)   # compare shapes

plt.figure(figsize=(9, 4))
plt.plot(f_single, mag_leak, "o-", label="rectangular (no window)")
plt.plot(f_single, mag_win, "s-", label="Hann window (rescaled)")
plt.title("Spectral leakage for a 10.5 Hz sine")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# TRY YOURSELF
# 1. Change N to 200 (zero padding is not used, you get more samples).
#    What happens to the frequency resolution fs/N?
# 2. Use fs = 40 Hz with the same 25 Hz tone and explain the peak.
