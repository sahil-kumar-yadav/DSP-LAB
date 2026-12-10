# DSP programs (Python)

Core Digital Signal Processing experiments. Each file has the aim, short
theory, code, printed checks and "TRY YOURSELF" tasks. Do the lessons in
`../python basics` first if you are new to Python.

| File | Topic |
|------|-------|
| `01_signal_generation.py` | Impulse, step, ramp, exponential, sinusoid |
| `02_nyquist_sampling.py` | Sampling and the Nyquist theorem |
| `03_aliasing.py` | Aliasing, alias-frequency formula, spectrum view |
| `04_signal_reconstruction.py` | Sinc interpolation and zero-order hold |
| `05_convolution.py` | Linear convolution, by hand and built-in |
| `06_correlation.py` | Auto- and cross-correlation, delay estimation |
| `07_dft_fft.py` | DFT from definition, FFT, Parseval, leakage |
| `08_fir_filter.py` | FIR low-pass design (window method) |
| `09_iir_filter.py` | Butterworth IIR design, `filtfilt` |
| `10_pole_zero_frequency_response.py` | Poles, zeros, stability, frequency response |

Setup: `pip install numpy matplotlib scipy`, then `python 02_nyquist_sampling.py`.
