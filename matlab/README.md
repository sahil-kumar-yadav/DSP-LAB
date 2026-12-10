# MATLAB basics for DSP Lab

Short lessons for people who have never coded. They follow the same order
as the Python lessons in `../python`, so you can compare the two languages.
Read each file from top to bottom, run it, then try the "TRY YOURSELF"
tasks at the end.

| File | Topic |
|------|-------|
| `01_variables.m` | Variables and assignment |
| `02_data_types.m` | double, integers, char/string, logical, complex |
| `03_operators.m` | Arithmetic, comparison, logical, math functions |
| `04_input_output.m` | `disp`, `fprintf`, `input` |
| `05_conditions.m` | `if`, `elseif`, `else`, `switch` |
| `06_loops.m` | `for`, `while`, `break`, `continue` |
| `07_arrays_and_matrices.m` | Vectors, matrices, indexing |
| `08_functions.m` | Functions and anonymous functions |
| `09_vector_operations.m` | Element-wise maths, no loops needed |
| `10_plotting.m` | `plot`, `stem`, `subplot` |
| `11_first_signal.m` | Generate and plot a sine wave with noise |

## How to run

MATLAB cannot run a script by typing its name if the name starts with a
digit. Use either:

- open the file and press the green **Run** button, or
- type `run('01_variables.m')` in the Command Window.

Use **Run Section** to execute one `%%` block at a time while learning.

`08_functions.m` needs MATLAB R2016b or newer (functions at the end of a
script).
