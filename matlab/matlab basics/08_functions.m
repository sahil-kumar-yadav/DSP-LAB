%% =====================================================================
%  Lesson 08: Functions
%  =====================================================================
%  A function is a named block of code that you can reuse.
%  You write it once (DEFINE) and use it many times (CALL).
%  You already used functions: disp(), length(), sum(), ...
%
%  Syntax:
%      function output = function_name(inputs)
%          ...code...
%      end
%
%  In MATLAB, functions written inside a script file MUST be placed at
%  the END of the file (this needs MATLAB R2016b or newer).
%  Another way: put each function in its own file named
%  function_name.m  (the file name must match the function name).
%
%  So read the lesson here, and the functions are at the bottom.

clear; clc; close all;

%% 1. A function with no input and no output
say_hello();
say_hello();                         % call as many times as you like

%% 2. A function with an input
greet('Asha');
greet('Rahul');

%% 3. A function that RETURNS a value
total = add_numbers(4, 6);
fprintf('4 + 6 = %d\n', total);
fprintf('Area of circle (r=2): %.2f\n', circle_area(2));

%% 4. Returning more than one value
[lowest, highest] = min_max([4 9 1 7]);
fprintf('lowest = %d, highest = %d\n', lowest, highest);

%% 5. Anonymous function: a tiny one-line function
%  name = @(inputs) expression
square = @(x) x.^2;
disp(square(5))                      % 25
disp(square([1 2 3]))                % 1 4 9

celsius_to_f = @(c) c * 9/5 + 32;
disp(celsius_to_f(100))              % 212

%% 6. A DSP-flavoured example: frequency to time period
fprintf('Period of 50 Hz: %.3f seconds\n', time_period(50));

%% TRY YOURSELF
%  1. Write a function is_even(n) that returns true or false.
%  2. Write an anonymous function that converts Fahrenheit to Celsius.

%% =====================================================================
%  FUNCTION DEFINITIONS (must stay at the end of the file)
%  =====================================================================
%  Variables inside a function are LOCAL: they exist only while the
%  function runs and cannot be seen outside.

function say_hello()
    disp('Hello from a function!')
end

function greet(name)
    fprintf('Hello, %s\n', name);
end

function result = add_numbers(a, b)
    result = a + b;                  % whatever is in "result" is returned
end

function area = circle_area(radius)
    area = pi * radius^2;
end

function [lo, hi] = min_max(values)
    lo = min(values);
    hi = max(values);
end

function T = time_period(frequency_hz)
    T = 1 / frequency_hz;
end
