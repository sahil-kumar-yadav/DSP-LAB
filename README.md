# DSP-LAB

<div align="center">

[![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange)](https://matplotlib.org/)
[![MATLAB](https://img.shields.io/badge/MATLAB-Experiments-red)](https://www.mathworks.com/products/matlab.html)

**A practical, beginner-friendly collection of Digital Signal Processing experiments and programming lessons.**

[Python track](#-python-track) · [MATLAB track](#-matlab-track) · [B.Tech experiments](#-btech-experiments) · [Quick start](#-quick-start)

</div>

---

## Overview

DSP-LAB combines the foundations of programming with hands-on Digital Signal Processing concepts. It is designed for students who want to learn DSP using either Python or MATLAB.

- Generate, combine, and visualize signals
- Understand sampling and signal reconstruction
- Explore Fourier analysis and frequency responses
- Implement and compare FIR filter designs
- Practice core programming concepts through short, focused lessons

## Learning paths

| Path | Best for | Environment |
|------|----------|-------------|
| [Python basics](./python/python%20basics/) | Beginners starting with code and NumPy | Python 3 |
| [MATLAB basics](./matlab/matlab%20basics/) | Students working in MATLAB | MATLAB |
| [Python DSP programs](./python/python%20dsp/) | Core DSP experiments in Python | Python 3, NumPy, SciPy |
| [MATLAB DSP programs](./matlab/matlab%20dsp/) | Core DSP experiments in MATLAB | MATLAB (Signal Processing Toolbox for 08, 09) |
| [B.Tech experiments](./python/btech/) | DSP lab notebooks and reports | Jupyter, NumPy, SciPy |

## Python track

The Python lessons use NumPy and Matplotlib and follow the same progression as the MATLAB lessons.

| Lesson | Topic |
|--------|-------|
| [01_variables.py](./python/python%20basics/01_variables.py) | Variables and assignment |
| [02_data_types.py](./python/python%20basics/02_data_types.py) | Numeric, text, boolean, and complex data |
| [03_operators.py](./python/python%20basics/03_operators.py) | Operators and the `math` module |
| [04_input_output.py](./python/python%20basics/04_input_output.py) | `print`, f-strings, and `input` |
| [05_conditions.py](./python/python%20basics/05_conditions.py) | Conditional logic |
| [06_loops.py](./python/python%20basics/06_loops.py) | `for` and `while` loops |
| [07_lists_and_dicts.py](./python/python%20basics/07_lists_and_dicts.py) | Lists, tuples, and dictionaries |
| [08_functions.py](./python/python%20basics/08_functions.py) | Defining reusable functions |
| [09_numpy_arrays.py](./python/python%20basics/09_numpy_arrays.py) | Array creation and vector operations |
| [10_plotting.py](./python/python%20basics/10_plotting.py) | Plotting and subplots |
| [11_first_signal.py](./python/python%20basics/11_first_signal.py) | Sine waves, signal addition, noise, and power |

Browse all files in the [Python track folder](./python/python%20basics/).

## MATLAB track

The MATLAB exercises mirror the Python curriculum. Open a script in MATLAB or run it from the Command Window.

| Lesson | Topic |
|--------|-------|
| [01_variables.m](./matlab/matlab%20basics/01_variables.m) | Variables and assignment |
| [02_data_types.m](./matlab/matlab%20basics/02_data_types.m) | Scalars, strings, logical values, and complex numbers |
| [03_operators.m](./matlab/matlab%20basics/03_operators.m) | Operators and built-in math functions |
| [04_input_output.m](./matlab/matlab%20basics/04_input_output.m) | Displaying and reading values |
| [05_conditions.m](./matlab/matlab%20basics/05_conditions.m) | Conditional statements and switches |
| [06_loops.m](./matlab/matlab%20basics/06_loops.m) | `for` and `while` loops |
| [07_arrays_and_matrices.m](./matlab/matlab%20basics/07_arrays_and_matrices.m) | Vectors, matrices, and indexing |
| [08_functions.m](./matlab/matlab%20basics/08_functions.m) | Functions and anonymous functions |
| [09_vector_operations.m](./matlab/matlab%20basics/09_vector_operations.m) | Element-wise operations and vectorization |
| [10_plotting.m](./matlab/matlab%20basics/10_plotting.m) | `plot`, `stem`, and `subplot` |
| [11_first_signal.m](./matlab/matlab%20basics/11_first_signal.m) | Sine waves, signal addition, noise, and power |

Additional MATLAB instructions are available in the [MATLAB guide](./matlab/README.md).

## DSP programs

After the basics, these programs cover the core DSP experiments. The Python and MATLAB versions follow the same order.

| # | Topic | Python | MATLAB |
|---|-------|--------|--------|
| 01 | Signal generation (impulse, step, ramp, sinusoid) | [py](./python/python%20dsp/01_signal_generation.py) | [m](./matlab/matlab%20dsp/01_signal_generation.m) |
| 02 | Sampling and the Nyquist theorem | [py](./python/python%20dsp/02_nyquist_sampling.py) | [m](./matlab/matlab%20dsp/02_nyquist_sampling.m) |
| 03 | Aliasing | [py](./python/python%20dsp/03_aliasing.py) | [m](./matlab/matlab%20dsp/03_aliasing.m) |
| 04 | Signal reconstruction (sinc and zero-order hold) | [py](./python/python%20dsp/04_signal_reconstruction.py) | [m](./matlab/matlab%20dsp/04_signal_reconstruction.m) |
| 05 | Linear convolution | [py](./python/python%20dsp/05_convolution.py) | [m](./matlab/matlab%20dsp/05_convolution.m) |
| 06 | Auto- and cross-correlation | [py](./python/python%20dsp/06_correlation.py) | [m](./matlab/matlab%20dsp/06_correlation.m) |
| 07 | DFT and FFT | [py](./python/python%20dsp/07_dft_fft.py) | [m](./matlab/matlab%20dsp/07_dft_fft.m) |
| 08 | FIR filter design (window method) | [py](./python/python%20dsp/08_fir_filter.py) | [m](./matlab/matlab%20dsp/08_fir_filter.m) |
| 09 | IIR filter design (Butterworth) | [py](./python/python%20dsp/09_iir_filter.py) | [m](./matlab/matlab%20dsp/09_iir_filter.m) |
| 10 | Poles, zeros, and frequency response | [py](./python/python%20dsp/10_pole_zero_frequency_response.py) | [m](./matlab/matlab%20dsp/10_pole_zero_frequency_response.m) |

## B.Tech experiments

The notebook collection focuses on sampled signals, Fourier analysis, and FIR filter design.

| Experiment | Notebook | Topic |
|------------|----------|-------|
| Lab 3 | [lab3.ipynb](./python/btech/lab3.ipynb) | Reconstruction of sampled signals using ZOH and FOH |
| Lab 4 | [labexp4.ipynb](./python/btech/labexp4.ipynb) | Finite sequences and FFT-based frequency analysis |
| Lab 5 | [lab5.ipynb](./python/btech/lab5.ipynb) | Type-I low-pass FIR filter design using windowing |
| Lab 6 | [lab6.ipynb](./python/btech/lab6.ipynb) | Frequency-sampled low-pass filter response |
| Lab 7 | [lab7.ipynb](./python/btech/lab7.ipynb) | FIR filter coefficient calculation and response |

PDF copies and supporting files for selected experiments are included in [`python/btech`](./python/btech/).

## Quick start

### Python

```bash
git clone https://github.com/sahil-kumar-yadav/DSP-LAB.git
cd DSP-LAB

python -m pip install numpy matplotlib scipy jupyter
jupyter notebook
```

Run a basic lesson directly:

```bash
python "python/python basics/11_first_signal.py"
```

Open any notebook under [`python/btech`](./python/btech/) with Jupyter.

### MATLAB

1. Open MATLAB and add the repository folder to the MATLAB path.
2. Navigate to [`matlab/matlab basics`](./matlab/matlab%20basics/).
3. Open a `.m` file.
4. Press **Run**, or execute `run('01_variables.m')` from the Command Window.

Because MATLAB scripts beginning with a digit cannot be run by typing only their names, use `run()` or the Run button.

## Repository structure

```text
DSP-LAB/
├── python/
│   ├── python basics/       # Beginner Python and NumPy lessons
│   ├── python dsp/          # DSP programs: sampling, FFT, filters
│   └── btech/               # Jupyter notebooks and lab PDFs
└── matlab/
    ├── matlab basics/       # MATLAB equivalents of the Python lessons
    └── matlab dsp/          # MATLAB equivalents of the DSP programs
```

## Contributing

Suggestions and improvements are welcome. When contributing:

- Keep examples short and beginner-friendly
- Add comments that explain why a step is used
- Include a plotting or numerical result where relevant
- Keep Python and MATLAB examples conceptually aligned

## License

No license is currently specified for this repository. Please contact the repository owner before using or distributing the material outside educational purposes.
