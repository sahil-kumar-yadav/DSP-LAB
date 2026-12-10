# DSP programs (MATLAB)

Core Digital Signal Processing experiments, same order as `../../python/python dsp`.
Each file has the aim, short theory, code, printed checks and "TRY YOURSELF"
tasks. Do the lessons in `../matlab basics` first if you are new to MATLAB.

| File | Topic | Toolbox needed |
|------|-------|----------------|
| `01_signal_generation.m` | Impulse, step, ramp, exponential, sinusoid | none |
| `02_nyquist_sampling.m` | Sampling and the Nyquist theorem | none |
| `03_aliasing.m` | Aliasing, alias-frequency formula, spectrum view | none |
| `04_signal_reconstruction.m` | Sinc interpolation and zero-order hold | none |
| `05_convolution.m` | Linear convolution, by hand and `conv` | none |
| `06_correlation.m` | Auto- and cross-correlation, delay estimation | none |
| `07_dft_fft.m` | DFT from definition, FFT, Parseval, leakage | none |
| `08_fir_filter.m` | FIR low-pass design (window method) | Signal Processing |
| `09_iir_filter.m` | Butterworth IIR design, `filtfilt` | Signal Processing |
| `10_pole_zero_frequency_response.m` | Poles, zeros, stability, frequency response | none |

## Notes

- Run with the green **Run** button, or `run('02_nyquist_sampling.m')`
  (file names starting with a digit cannot be typed as a command).
- Scripts with local functions at the bottom (03, 04, 07) need R2016b or newer.
- `xline` needs R2018b or newer. On older versions replace it with `line`.
