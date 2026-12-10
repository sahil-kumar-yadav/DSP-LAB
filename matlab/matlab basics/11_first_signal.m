%% =====================================================================
%  Lesson 11: Your first signal (putting it all together)
%  =====================================================================
%  We use variables, functions, arrays and plots to generate and plot
%  a sine wave, then add another one and some noise.
%
%      x(t) = A * sin(2 * pi * f * t)
%
%      A  = amplitude (height of the wave)
%      f  = frequency in Hz (cycles per second)
%      t  = time in seconds

clear; clc; close all;

%% 1. Choose parameters
A = 2;                               % amplitude
f = 5;                               % frequency = 5 Hz
fs = 100;                            % sampling frequency: 100 samples/s
duration = 1;                        % seconds

%% 2. Make the time axis
%  Time between two samples is 1/fs.
t = 0:1/fs:duration - 1/fs;          % 0, 0.01, ... 0.99
fprintf('Number of samples: %d\n', length(t));    % 100

%% 3. Generate the signal
x = A * sin(2*pi*f*t);

%% 4. A reusable (anonymous) function that builds a sine wave
make_sine = @(amplitude, freq, t) amplitude * sin(2*pi*freq*t);

x1 = make_sine(1, 5, t);             % 5 Hz
x2 = make_sine(0.5, 20, t);          % 20 Hz, smaller
x_sum = x1 + x2;                     % signals can simply be added

%% 5. Add random noise (randn gives random numbers around 0)
rng(0);                              % same random numbers every run
noise = 0.2 * randn(size(t));
x_noisy = x_sum + noise;

%% 6. A simple measurement: average power of the signal
%  power = mean of x squared
power_x = mean(x .^ 2);
fprintf('Average power of x(t): %.3f\n', power_x);  % A^2/2 = 2.0

%% 7. Plot everything
figure;

subplot(3, 1, 1);
plot(t, x);
title('5 Hz sine, amplitude 2');
ylabel('x(t)');
grid on;

subplot(3, 1, 2);
plot(t, x_sum);
title('5 Hz + 20 Hz');
ylabel('x(t)');
grid on;

subplot(3, 1, 3);
plot(t, x_noisy);
title('5 Hz + 20 Hz + noise');
xlabel('Time (s)');
ylabel('x(t)');
grid on;

%% TRY YOURSELF
%  1. Change fs to 20. What happens to the 20 Hz wave? (Look up
%     "aliasing" and the Nyquist theorem: fs must be more than 2*f.)
%  2. Generate a cosine wave and compare it with the sine wave.
