%% =====================================================================
%  Lesson 02: Data types
%  =====================================================================
%  Every value in MATLAB has a TYPE (also called a "class").
%  class(value) tells you the type.

clear; clc; close all;

%% 1. double: the default type for ALL numbers
%  MATLAB stores both 5 and 5.5 as "double" (decimal numbers).
n = 42;
disp(class(n))                 % double
x = 3.14159;
disp(class(x))                 % double

% Scientific notation: 2.5e3 means 2.5 x 10^3
f = 2.5e3;
disp(f)                        % 2500

%% 2. Integer types (used for images, audio samples, etc.)
k = int8(100);                 % whole number from -128 to 127
disp(class(k))
u = uint8(200);                % whole number from 0 to 255
disp(class(u))
disp(uint8(300))               % 255: values too big get clipped

%% 3. char and string: text
word = 'DSP';                  % char array: single quotes
disp(class(word))
sentence = "Digital Signal Processing";   % string: double quotes
disp(class(sentence))
disp(length(word))             % 3 characters

%% 4. logical: only true (1) or false (0)
is_sampled = true;
disp(class(is_sampled))
r = (5 > 3);                   % comparison gives a logical value
disp(r)

%% 5. complex numbers (very useful in signal processing)
z = 3 + 4i;
disp(real(z))                  % 3
disp(imag(z))                  % 4
disp(abs(z))                   % 5   (magnitude)
disp(angle(z))                 % phase in radians
disp(conj(z))                  % 3 - 4i

%% 6. Type conversion
disp(double(uint8(7)))         % back to double
disp(num2str(100))             % number -> text '100'
disp(str2double('3.5') * 2)    % text -> number, result 7
disp(int32(3.9))               % 4   (MATLAB ROUNDS, Python cuts)

%% 7. Checking a type
disp(isnumeric(5))             % 1 (true)
disp(ischar('hi'))             % 1
disp(islogical(true))          % 1

%% TRY YOURSELF
%  1. Create the complex number 2 - 5i and display its magnitude.
%  2. Convert the text '12.5' into a number and add 1 to it.
