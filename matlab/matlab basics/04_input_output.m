%% =====================================================================
%  Lesson 04: Input and Output
%  =====================================================================
%  OUTPUT: showing results using disp() and fprintf()
%  INPUT : asking the user to type something using input()

clear; clc; close all;

%% 1. disp(): simple display
disp('Hello, World!')
disp(2 + 3)
disp(['Total = ', num2str(25)])      % join text with [ ] and num2str

%% 2. fprintf(): formatted output
%  Write the text, and put a placeholder where a value should go:
%     %d   whole number
%     %f   decimal number     (%.2f = 2 digits after the point)
%     %e   scientific notation
%     %s   text
%     \n   new line           \t   tab
name = 'Sahil';
freq = 50;
fprintf('Hello %s, the frequency is %d Hz\n', name, freq);

value = 3.14159265;
fprintf('Pi is about %.2f\n', value);       % 3.14
fprintf('Pi is about %.4f\n', value);       % 3.1416
fprintf('Small number: %.2e\n', 0.000123);  % 1.23e-04

% Several values: they fill the placeholders in order
fprintf('x = %d, y = %d, sum = %d\n', 4, 6, 4 + 6);

% Without \n the next output continues on the same line
fprintf('Loading...');
fprintf('done\n');

%% 3. input(): ask the user to type
%  These lines are commented out so the file runs without stopping.
%  Remove the % in front of them to try.
%
%  r = input('Enter radius: ');            % user types a number
%  area = pi * r^2;
%  fprintf('Area = %.2f\n', area);
%
%  user_name = input('Enter your name: ', 's');   % 's' = read as text
%  fprintf('Welcome %s\n', user_name);

% Same idea with a fixed value so you can see the result right now:
r = 2.5;                                    % pretend the user typed 2.5
area = pi * r^2;
fprintf('Area = %.2f\n', area);

%% 4. Semicolon reminder
x = 10          % shows:  x = 10
y = 20;         % shows nothing
disp(y)         % now we choose to show it

%% TRY YOURSELF
%  1. Ask the user for two numbers and print their sum.
%  2. Ask for a temperature in Celsius and print it in Fahrenheit
%     (F = C * 9/5 + 32).
