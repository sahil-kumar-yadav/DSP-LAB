%% =====================================================================
%  Lesson 01: Variables
%  =====================================================================
%  A line that starts with % is a COMMENT. MATLAB ignores it.
%  A line that starts with %% begins a new SECTION. You can run one
%  section at a time with the "Run Section" button.
%
%  How to run this file:
%    Open it in MATLAB and press the green "Run" button.
%    (File names starting with a digit cannot be typed as a command,
%    so use the Run button, or type:  run('01_variables.m') )
%
%  WHAT IS A VARIABLE?
%  A variable is a named box that stores a value.
%  You create it with the = sign. This is called ASSIGNMENT.
%      name = value
%  It does NOT mean "equal" like in maths. It means "store the value
%  on the right into the name on the left".

clear; clc; close all;   % clear variables, clear screen, close figures
                         % (good habit at the top of every script)

%% 1. Creating variables
age = 20                 % NO semicolon: MATLAB shows the result
age = 21;                % WITH semicolon: result is hidden
disp(age)                % disp() shows a value on the screen

%% 2. Using variables in calculations
a = 5;
b = 3;
c = a + b;
disp(c)

%% 3. Updating a variable using its own old value
count = 10;
count = count + 1;       % take old count (10), add 1, store back (11)
disp(count)

%% 4. Special built-in variables
disp(pi)                 % 3.1416
disp(exp(1))             % e = 2.7183
z = 3 + 4i;              % i or j is the imaginary unit
disp(z)
disp(abs(z))             % magnitude = 5
disp(Inf)                % infinity
disp(NaN)                % "Not a Number", e.g. 0/0
% ans stores the result of an expression you did not assign:
2 + 3;
disp(ans)

%% 5. Seeing what variables exist
whos                     % lists all variables with size and type
% who                    % shorter list (names only)

%% =====================================================================
%  RULES FOR VARIABLE NAMES
%  =====================================================================
%  1. Letters, digits and underscore _ only.
%  2. Must START with a letter:   2cat is WRONG, cat2 is OK
%  3. No spaces: use my_name
%  4. Names are case-sensitive: Age and age are DIFFERENT.
%  5. Do not use keywords (if, for, while, end, function, ...) as names.
%  6. Do not name a variable after a function, like sin or sum,
%     because you will hide that function.

sampling_rate = 8000;
fprintf('Sampling rate is %d Hz\n', sampling_rate);

%% TRY YOURSELF
%  1. Create variables for your age and birth year, print them.
%  2. Make length and width variables, compute the area, print it.
