%% =====================================================================
%  Lesson 05: Conditions (if / elseif / else)
%  =====================================================================
%  A condition lets your program make DECISIONS.
%  It runs some code only when something is true.
%
%  VERY IMPORTANT: every if must be closed with the word  end.
%  (Indentation is only for looks in MATLAB, but please keep it neat.)

clear; clc; close all;

%% 1. Simple if
temperature = 35;
if temperature > 30
    disp('It is hot')
end
disp('This line always runs')

%% 2. if ... else
number = 7;
if mod(number, 2) == 0
    fprintf('%d is even\n', number);
else
    fprintf('%d is odd\n', number);
end

%% 3. if ... elseif ... else  (many choices; first true one wins)
%  Note: it is  elseif  (one word), not "else if".
marks = 78;
if marks >= 90
    grade = 'A';
elseif marks >= 75
    grade = 'B';
elseif marks >= 60
    grade = 'C';
else
    grade = 'F';
end
fprintf('Marks %d -> Grade %s\n', marks, grade);

%% 4. Combining conditions
%  && means AND,  || means OR,  ~ means NOT
x = 12;
if x > 10 && x < 20
    disp('x is between 10 and 20')
end

day = 'Sunday';
if strcmp(day, 'Saturday') || strcmp(day, 'Sunday')
    disp('Weekend')
end
%  To compare TEXT, use strcmp(a, b), not ==

%% 5. switch: neat way to choose between many exact values
choice = 2;
switch choice
    case 1
        disp('One')
    case 2
        disp('Two')
    case {3, 4}
        disp('Three or four')
    otherwise
        disp('Something else')
end

%% 6. Nested if (an if inside an if)
num = 15;
if num > 0
    if mod(num, 5) == 0
        disp('Positive and divisible by 5')
    end
end

%% TRY YOURSELF
%  1. Display "positive", "negative" or "zero" for a number.
%  2. Check whether a year is a leap year.
%     (divisible by 4, but not by 100 unless also by 400)
