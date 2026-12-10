%% =====================================================================
%  DSP 04: Signal reconstruction from samples
%  =====================================================================
%  AIM: Rebuild a continuous signal from its samples using
%       (a) ideal sinc interpolation, and
%       (b) zero-order hold (staircase).
%
%  THEORY
%    If fs > 2 f_max, the signal can be rebuilt EXACTLY by the
%    Whittaker-Shannon interpolation formula:
%
%        x_r(t) = sum over n of  x[n] * sinc( (t - n*Ts) / Ts )
%
%    where sinc(u) = sin(pi u) / (pi u). Each sample puts a sinc "bump"
%    at its own instant; the bumps add up to the original wave.
%    This equals ideal low-pass filtering of the impulse train.
%
%    Zero-order hold (ZOH) simply holds each sample value until the
%    next one. It is simple (a real DAC does this) but gives steps.
%
%  The sinc function is written at the bottom of this file, so the
%  Signal Processing Toolbox is NOT needed.

clear; clc; close all;

%% 1. Original signal: two sines, f_max = 7 Hz
x_of_t = @(t) sin(2*pi*3*t) + 0.5*cos(2*pi*7*t);

f_max = 7;
duration = 2;
t = linspace(0, duration, 4000);         % dense time axis
x_true = x_of_t(t);

%% 2. Sample, reconstruct and compare for three sampling rates
figure('Position', [100 100 900 900]);
fs_list = [40 16 10];

for row = 1:3
    fs = fs_list(row);
    Ts = 1 / fs;
    n  = 0:(duration*fs - 1);            % sample numbers
    x_n = x_of_t(n * Ts);                % the samples

    % --- sinc interpolation: build a (len(t) x len(n)) matrix of bumps
    bumps  = my_sinc((t(:) - n(:)' * Ts) / Ts);
    x_sinc = bumps * x_n(:);             % add up all the bumps
    x_sinc = x_sinc';

    % --- zero-order hold: use the most recent sample
    idx   = floor(t / Ts) + 1;           % MATLAB indices start at 1
    idx   = min(idx, length(x_n));
    x_zoh = x_n(idx);

    % Error, ignoring the first and last half second (edge effects,
    % because the ideal formula needs infinitely many samples)
    mid = (t > 0.5) & (t < duration - 0.5);
    err_sinc = sqrt(mean((x_true(mid) - x_sinc(mid)).^2));
    err_zoh  = sqrt(mean((x_true(mid) - x_zoh(mid)).^2));
    if fs > 2*f_max
        status = 'fs > 2 f_max';
    else
        status = 'fs < 2 f_max';
    end
    fprintf('fs = %2d Hz (%s):  RMS error  sinc = %.4f   ZOH = %.4f\n', ...
            fs, status, err_sinc, err_zoh);

    subplot(3, 1, row);
    plot(t, x_true, 'b', 'LineWidth', 1.2); hold on;
    plot(t, x_sinc, 'g--', 'LineWidth', 1.2);
    plot(t, x_zoh, 'm', 'LineWidth', 0.7);
    stem(n * Ts, x_n, 'r', 'filled');
    hold off;
    title(sprintf('fs = %d Hz (%s)', fs, status));
    ylabel('Amplitude'); grid on;
    legend('original', 'sinc reconstruction', 'zero-order hold', ...
           'samples', 'Location', 'northeast');
end
xlabel('Time (s)');

%% OBSERVATION
%    fs = 40 Hz : sinc reconstruction matches the original almost
%                 exactly. ZOH is blocky.
%    fs = 16 Hz : fs > 2*7 = 14, so exact reconstruction is still
%                 possible in theory, but with few samples per cycle and
%                 a finite record the error is bigger.
%    fs = 10 Hz : fs < 14, the 7 Hz component aliases to 3 Hz, so the
%                 reconstruction is WRONG even with the ideal formula.
%
%% TRY YOURSELF
%  1. Try fs = 15 and fs = 14. What do you see right at the Nyquist rate?
%  2. Increase duration to 6 s and see how the sinc error shrinks.

%% =====================================================================
%  LOCAL FUNCTIONS (must stay at the end of the file)
%  =====================================================================
function s = my_sinc(u)
    % Normalised sinc: sin(pi u)/(pi u), with value 1 at u = 0.
    s = ones(size(u));
    nz = (u ~= 0);
    s(nz) = sin(pi*u(nz)) ./ (pi*u(nz));
end
