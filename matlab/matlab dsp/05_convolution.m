%% =====================================================================
%  DSP 05: Linear convolution
%  =====================================================================
%  AIM: Find the output of an LTI system for input x[n] and impulse
%       response h[n].
%
%  THEORY
%    y[n] = sum over k of  x[k] * h[n - k]
%
%    Steps (graphical method): flip h, slide it over x, multiply
%    overlapping samples, add them up.
%    If x has length L and h has length M, then y has length L + M - 1.
%    Convolution is commutative: x*h = h*x.

clear; clc; close all;

x = [1 2 3 4];
h = [1 1 1];

%% 1. Convolution written by hand using the formula (two loops)
%  MATLAB indices start at 1, so n, k below are "index - 1" in the maths.
L = length(x);
M = length(h);
N = L + M - 1;                           % output length
y_manual = zeros(1, N);

for n = 1:N                              % for each output sample
    for k = 1:L                          % sum over input samples
        m = n - k + 1;                   % index of h[n-k]
        if m >= 1 && m <= M              % h exists only here
            y_manual(n) = y_manual(n) + x(k) * h(m);
        end
    end
end

disp('x            :'); disp(x);
disp('h            :'); disp(h);
disp('y (manual)   :'); disp(y_manual);

%% 2. Built-in function
y_builtin = conv(x, h);
disp('y (conv)     :'); disp(y_builtin);
fprintf('Same result?   : %d\n', isequal(y_manual, y_builtin));

%% 3. Checks
fprintf('Length check   : L + M - 1 = %d and length(y) = %d\n', N, length(y_builtin));
fprintf('Commutative    : %d\n', isequal(conv(x, h), conv(h, x)));
fprintf('Sum rule       : sum(y) = %d = sum(x)*sum(h) = %d\n', ...
        sum(y_builtin), sum(x) * sum(h));

%% 4. A practical example: 5-point moving average smooths noise
rng(1);
t = linspace(0, 1, 200);
clean = sin(2*pi*3*t);
noisy = clean + 0.4 * randn(size(t));
h_avg = ones(1, 5) / 5;                  % moving-average impulse response
smooth = conv(noisy, h_avg, 'same');     % same length as input

%% 5. Plots
figure;
subplot(3, 1, 1); stem(0:L-1, x, 'filled');         title('x[n]');
subplot(3, 1, 2); stem(0:M-1, h, 'filled');         title('h[n]');
subplot(3, 1, 3); stem(0:N-1, y_builtin, 'filled'); title('y[n] = x[n] * h[n]');
for k = 1:3
    subplot(3, 1, k); grid on; xlabel('n');
end

figure;
plot(t, noisy, 'Color', [0.7 0.7 0.7]); hold on;
plot(t, smooth, 'r');
plot(t, clean, 'b--');
hold off;
legend('noisy', 'after 5-point moving average', 'clean');
title('Convolution as a filter');
xlabel('Time (s)'); grid on;

%% TRY YOURSELF
%  1. Convolve x = [1 2 3] with h = [0 1 0.5] by hand, then check.
%  2. Convolve any signal with the unit impulse [1]. What do you get?
