%% =====================================================================
%  Lesson 10: Plotting
%  =====================================================================
%  Plots help you SEE your data. In DSP you will plot signals a lot.
%  Plotting is built into MATLAB: no extra install needed.

clear; clc; close all;

%% 1. The simplest plot: y against x
x = linspace(0, 2*pi, 200);          % 200 points from 0 to 2*pi
y = sin(x);

figure;                              % open a new figure window
plot(x, y);                          % draw the line
title('Sine wave');                  % title on top
xlabel('x (radians)');               % label for the x axis
ylabel('sin(x)');                    % label for the y axis
grid on;                             % show grid lines

%% 2. Many curves in one plot, with a legend
figure;
plot(x, sin(x), 'b', x, cos(x), 'r--');   % 'b' = blue, 'r--' = red dashed
legend('sin(x)', 'cos(x)');
title('Sine and cosine');
grid on;

%  Another way to put many curves in one plot: hold on
figure;
plot(x, sin(x));
hold on;                             % keep the old curve
plot(x, sin(2*x));
hold off;
legend('sin(x)', 'sin(2x)');
grid on;

%% 3. Stem plot: used for DISCRETE signals (separate samples)
n = 0:10;                            % sample numbers
xn = n .^ 2;
figure;
stem(n, xn);
title('Discrete signal x[n] = n^2');
xlabel('n');
ylabel('x[n]');

%% 4. Subplots: several small plots in one window
%  subplot(rows, columns, position)
figure;
subplot(2, 1, 1);                    % 2 rows, 1 column, first plot
plot(x, sin(x));
title('Top: sine');

subplot(2, 1, 2);                    % second plot
plot(x, cos(x), 'g');
title('Bottom: cosine');

%% 5. Line styles and colours (quick table)
%  Colours: r red, g green, b blue, k black, m magenta, c cyan
%  Styles : -  solid,  --  dashed,  :  dotted,  o  circles,  *  stars
%  Example: plot(x, y, 'k:')  black dotted line
%  Save a figure as an image:  saveas(gcf, 'myplot.png')

%% TRY YOURSELF
%  1. Plot y = x^2 for x from -5 to 5.
%  2. Plot sin(x) and sin(2x) together with a legend.
