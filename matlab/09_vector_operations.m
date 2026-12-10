%% =====================================================================
%  Lesson 09: Vector operations (maths on whole arrays)
%  =====================================================================
%  MATLAB can do maths on a WHOLE array at once, without a loop.
%  This is called vectorisation. It is shorter and much faster.

clear; clc; close all;

%% 1. Element-by-element maths
x = [1 2 3];
y = [10 20 30];
disp(x + y)                          % 11 22 33
disp(x - y)                          % -9 -18 -27
disp(x * 2)                          % 2 4 6   (number times array is fine)

%% 2. The dot operators:  .*   ./   .^
%  Use a DOT when you want element-by-element multiplication,
%  division or power between two arrays.
disp(x .* y)                         % 10 40 90
disp(y ./ x)                         % 10 10 10
disp(x .^ 2)                         % 1 4 9
%  Forgetting the dot (x * y) gives an error or a different answer,
%  because * means matrix multiplication.

%% 3. Math functions work on whole arrays
angles = [0 pi/2 pi];
disp(sin(angles))                    % 0 1 0 (tiny rounding error at pi)
disp(round(sin(angles) * 1000) / 1000)

%% 4. Loop version versus vector version (same result)
n = 1:5;

squares_loop = zeros(1, 5);
for k = 1:5
    squares_loop(k) = n(k)^2;
end

squares_vec = n .^ 2;                % one line, no loop
disp(isequal(squares_loop, squares_vec))     % 1 = same answer

%% 5. Useful summary functions
v = [5 10 15 20 25];
fprintf('sum  = %d\n', sum(v));
fprintf('mean = %.1f\n', mean(v));
fprintf('max  = %d\n', max(v));
fprintf('min  = %d\n', min(v));
disp(cumsum(v))                      % running total
disp(v(v > 12))                      % elements bigger than 12
disp(find(v > 12))                   % POSITIONS of those elements

%% 6. Dot product and length of a vector
a = [1 2 3];
b = [4 5 6];
disp(sum(a .* b))                    % 32  (dot product, by hand)
disp(dot(a, b))                      % 32  (built-in)
disp(norm(a))                        % sqrt(1+4+9) = 3.7417

%% 7. Time axis, as used in every DSP experiment
fs = 10;                             % samples per second
t = 0:1/fs:1;                        % 0, 0.1, 0.2, ... 1.0
disp(length(t))                      % 11 points
disp(t)

%% TRY YOURSELF
%  1. Make n = 1:20 and display n squared using .^
%  2. Make 100 points from 0 to 2*pi using linspace and take the cosine.
