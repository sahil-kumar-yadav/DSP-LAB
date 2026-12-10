%% =====================================================================
%  Lesson 06: Loops
%  =====================================================================
%  A loop repeats a block of code many times, so you do not have to
%  write the same line again and again.
%  MATLAB has two loops: for and while.
%  Every loop must be closed with the word  end.

clear; clc; close all;

%% 1. for loop
%  1:5 means the list 1, 2, 3, 4, 5  (BOTH ends included)
for i = 1:5
    fprintf('i = %d\n', i);
end

% start:step:stop
for i = 0:2:10
    fprintf('%d ', i);               % 0 2 4 6 8 10
end
fprintf('\n');

for i = 5:-1:1                       % counting down
    fprintf('%d ', i);               % 5 4 3 2 1
end
fprintf('\n');

%% 2. Example: sum of numbers 1 to 10
total = 0;                           % start with an empty total
for i = 1:10
    total = total + i;
end
fprintf('Sum 1..10 = %d\n', total);  % 55

%% 3. Looping over the items of an array
fruits = {'apple', 'banana', 'mango'};      % a cell array holds text
for k = 1:length(fruits)
    fprintf('I like %s\n', fruits{k});
end

%% 4. while loop: repeats AS LONG AS the condition is true
n = 1;
while n <= 5
    fprintf('n = %d\n', n);
    n = n + 1;                       % without this the loop never ends!
end

%% 5. break and continue
for i = 1:9
    if i == 5
        break                        % stop the whole loop
    end
    fprintf('break demo: %d\n', i);
end

for i = 1:5
    if i == 3
        continue                     % skip only this round
    end
    fprintf('continue demo: %d\n', i);
end

%% 6. Nested loops: multiplication table
for row = 1:3
    for col = 1:3
        fprintf('%d\t', row * col);
    end
    fprintf('\n');                   % new line after each row
end

%% 7. Building an array inside a loop
squares = zeros(1, 5);               % make space first (good habit)
for k = 1:5
    squares(k) = k^2;
end
disp(squares)                        % 1 4 9 16 25

%% TRY YOURSELF
%  1. Print the table of 7 up to 7 x 10.
%  2. Compute 5! (factorial) = 5*4*3*2*1 using a loop.
