%% =====================================================================
%  DSP 02: Sampling and the Nyquist theorem
%  =====================================================================
%  AIM: Sample a continuous signal at different rates and see when the
%       samples still describe the signal properly.
%
%  THEORY
%    Sampling theorem: a signal with highest frequency f_max can be
%    recovered exactly from its samples only if
%
%          fs > 2 * f_max          (fs = sampling frequency)
%
%    2 * f_max is called the NYQUIST RATE.
%    fs / 2 is called the NYQUIST FREQUENCY (highest frequency a given
%    fs can represent).
%
%    Sampling means taking x[n] = x(n * Ts), where Ts = 1/fs.

clear; clc; close all;

f = 5;                                   % signal frequency in Hz
f_max = f;
fprintf('Signal frequency   : %d Hz\n', f);
fprintf('Nyquist rate       : %d Hz\n', 2 * f_max);

% "Continuous" signal: so many points that it looks smooth
t_cont = linspace(0, 1, 2000);
x_cont = sin(2*pi*f*t_cont);

% Three sampling frequencies: well above, a little above, and below Nyquist
rates  = [50 12 8];
labels = {'fs = 50 Hz  (oversampled, fs > 2f)', ...
          'fs = 12 Hz  (just above Nyquist rate)', ...
          'fs = 8 Hz   (below Nyquist rate: aliasing)'};

figure('Position', [100 100 800 800]);

for k = 1:3
    fs = rates(k);
    Ts = 1 / fs;
    n  = 0:Ts:1-Ts;                      % sampling instants 0, Ts, 2Ts...
    x_s = sin(2*pi*f*n);                 % samples x[n] = x(n Ts)

    subplot(3, 1, k);
    plot(t_cont, x_cont, 'b', 'LineWidth', 0.8); hold on;
    stem(n, x_s, 'r', 'filled');
    hold off;
    title(labels{k});
    ylabel('Amplitude'); grid on;
    legend('x(t)', 'samples', 'Location', 'northeast');

    if fs > 2 * f_max
        ok = 'YES';
    else
        ok = 'NO';
    end
    fprintf('fs = %3d Hz -> samples per cycle = %.1f, Nyquist satisfied? %s\n', ...
            fs, fs / f, ok);
end
xlabel('Time (s)');

%% OBSERVATION
%    fs = 50 Hz : the samples follow the wave closely.
%    fs = 12 Hz : fs > 2f, so reconstruction is possible but needs an
%                 ideal interpolator (see program 04).
%    fs = 8 Hz  : fs < 2f, the samples look like a slower wave. The
%                 original 5 Hz information is lost (see program 03).
%
%% TRY YOURSELF
%  1. Change f to 10 Hz and find the minimum fs from the printed table.
%  2. What happens when fs is exactly 2f? Try fs = 10 for sin(2 pi 5 t)
%     and then for cos(2 pi 5 t).
