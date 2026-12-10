%% =====================================================================
%  Lesson 03: Operators
%  =====================================================================
%  Operators are symbols that perform an action on values.

clear; clc; close all;

a = 17;
b = 5;

%% 1. Arithmetic operators
fprintf('a + b   = %d\n', a + b);        % addition        -> 22
fprintf('a - b   = %d\n', a - b);        % subtraction     -> 12
fprintf('a * b   = %d\n', a * b);        % multiplication  -> 85
fprintf('a / b   = %.2f\n', a / b);      % division        -> 3.40
fprintf('a ^ b   = %d\n', a ^ b);        % power
fprintf('mod     = %d\n', mod(a, b));    % remainder       -> 2
fprintf('floor   = %d\n', floor(a / b)); % whole part      -> 3

% Order of operations is the same as in maths
disp(2 + 3 * 4)                          % 14
disp((2 + 3) * 4)                        % 20

%% 2. Comparison operators (answer is 1 = true or 0 = false)
disp(a == b)                             % equal to
disp(a ~= b)                             % NOT equal to  (note the ~ )
disp(a > b)                              % greater than
disp(a < b)                              % less than
disp(a >= 17)                            % greater than or equal
disp(a <= 10)                            % less than or equal
% Careful: = stores a value, == compares two values.

%% 3. Logical operators
x = 8;
disp(x > 5 && x < 10)                    % && means AND
disp(x < 5 || x > 7)                     % || means OR
disp(~(x > 5))                           % ~  means NOT

%% 4. Math functions (angles are in RADIANS)
disp(sqrt(16))                           % 4
disp(sin(pi / 2))                        % 1
disp(cos(0))                             % 1
disp(exp(1))                             % 2.7183
disp(log(exp(2)))                        % 2   (log = natural log)
disp(log10(1000))                        % 3
disp(abs(-7))                            % 7
disp(round(3.14159 * 100) / 100)         % 3.14

% Degrees to radians: sin of 30 degrees
disp(sind(30))                           % 0.5  (sind takes degrees)

%% 5. IMPORTANT: * versus .*  (you will see this in lesson 09)
%  For single numbers there is no difference. For arrays,
%  * is matrix multiplication and .* is element-by-element.

%% TRY YOURSELF
%  1. Find the remainder when 100 is divided by 7.
%  2. Check if a number is even using mod(n, 2) == 0.
