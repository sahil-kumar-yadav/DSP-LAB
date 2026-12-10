%% =====================================================================
%  Lesson 07: Arrays and matrices
%  =====================================================================
%  MATLAB = "MATrix LABoratory". Everything in MATLAB is an array.
%  A single number is just a 1x1 array.

clear; clc; close all;

%% 1. Row vector: separate items with spaces or commas
marks = [70 85 90 65]
disp(length(marks))                  % how many items -> 4

%% 2. Column vector: separate items with semicolons
col = [1; 2; 3]

%% 3. INDEXING: MATLAB counts from 1 (not 0 like Python!)
disp(marks(1))                       % first item  -> 70
disp(marks(3))                       % third item  -> 90
disp(marks(end))                     % last item   -> 65

marks(2) = 88;                       % change an item
disp(marks)

marks(end + 1) = 100;                % add at the end
disp(marks)

%% 4. SLICING: array(start:stop)  (BOTH ends included)
nums = [10 20 30 40 50 60];
disp(nums(2:4))                      % 20 30 40
disp(nums(1:3))                      % 10 20 30
disp(nums(4:end))                    % 40 50 60
disp(nums(1:2:end))                  % 10 30 50  (every 2nd item)

%% 5. Creating arrays quickly
a = 0:2:10                           % start:step:stop
b = linspace(0, 1, 5)                % 5 evenly spaced points, 0 to 1
z = zeros(1, 4)                      % 0 0 0 0
o = ones(2, 3)                       % 2x3 matrix of ones

%% 6. Useful functions
disp(sum(nums))
disp(mean(nums))
disp(min(nums))
[m, idx] = max(nums);                % max value AND where it is
fprintf('max = %d at position %d\n', m, idx);
disp(sort([3 1 2]))

%% 7. Matrices (2-D arrays)
M = [1 2 3;
     4 5 6]                          % 2 rows, 3 columns
disp(size(M))                        % [2 3]
disp(M(1, 2))                        % row 1, column 2 -> 2
disp(M(:, 3))                        % all rows, column 3 -> [3; 6]
disp(M(2, :))                        % row 2, all columns -> 4 5 6
disp(M')                             % transpose (swap rows and columns)

%% 8. Matrix multiplication versus element-by-element
A = [1 2; 3 4];
B = [5 6; 7 8];
disp(A * B)                          % true matrix multiplication
disp(A .* B)                         % element by element (note the dot)

%% 9. Logical indexing: pick elements that satisfy a condition
v = [5 10 15 20 25];
disp(v(v > 12))                      % 15 20 25

%% TRY YOURSELF
%  1. Make a vector of 5 numbers and display their average.
%  2. Make a vector of the first 10 even numbers using start:step:stop.
