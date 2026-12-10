%% =====================================================================
%  DSP 03: Aliasing
%  =====================================================================
%  AIM: Show that a frequency above fs/2 appears as a LOWER, false
%       frequency after sampling.
%
%  THEORY
%    When fs < 2 f, the frequency f is "folded" back into the range
%    -fs/2 ... +fs/2. The apparent frequency is
%
%          f_alias = f - k * fs        (k = the integer that brings
%                                       f_alias into [-fs/2, fs/2])
%
%    Example: f = 9 Hz, fs = 10 Hz  ->  f_alias = 9 - 10 = -1 Hz,
%    which looks like a 1 Hz wave. Two different signals give the
%    SAME samples.

clear; clc; close all;

fs = 10;                                 % sampling frequency (Hz)
f1 = 1;                                  % true low frequency
f2 = 9;                                  % high frequency, above fs/2 = 5

%% 1. Same samples from two different signals
n = 0:fs;                                % 0 ... 10 (one second)
t = n / fs;                              % sampling instants
x1_samples = sin(2*pi*f1*t);
x2_samples = sin(2*pi*f2*t);
disp('Samples of 1 Hz sine:'); disp(round(x1_samples, 3));
disp('Samples of 9 Hz sine:'); disp(round(x2_samples, 3));
same = all(abs(x2_samples + x1_samples) < 1e-10);
fprintf('9 Hz samples equal MINUS the 1 Hz samples? %d\n', same);
fprintf('(9 Hz aliases to -1 Hz, so the wave looks flipped)\n');

%% 2. Plot
t_cont = linspace(0, 1, 2000);
figure;
plot(t_cont, sin(2*pi*f1*t_cont), 'b'); hold on;
plot(t_cont, sin(2*pi*f2*t_cont), 'g');
stem(t, x2_samples, 'r', 'filled');
hold off;
title('Aliasing: the 9 Hz wave looks like a 1 Hz wave when fs = 10 Hz');
xlabel('Time (s)'); ylabel('Amplitude');
legend('1 Hz', '9 Hz', 'samples (fs = 10 Hz)', 'Location', 'northeast');
grid on;

%% 3. A function that predicts the alias frequency (see bottom of file)
fprintf('\n f (Hz)  fs (Hz)  apparent frequency (Hz)\n');
for f = [1 3 5 6 9 11 14]
    fprintf('%6d  %7d  %8.1f\n', f, fs, alias_frequency(f, fs));
end

%% 4. Spectrum view: where does the energy appear?
fs2 = 100;
t2 = 0:1/fs2:1-1/fs2;
x = sin(2*pi*70*t2);                     % 70 Hz, but fs/2 = 50 Hz
N = length(x);
X = abs(fft(x)) / N * 2;                 % amplitude
freqs = (0:N-1) * fs2 / N;
half = 1:N/2;                            % positive frequencies only
[~, imax] = max(X(half));
fprintf('\n70 Hz sampled at 100 Hz shows up at %d Hz (prediction: %d Hz)\n', ...
        freqs(imax), abs(alias_frequency(70, 100)));

figure;
stem(freqs(half), X(half), 'filled');
title('Spectrum of a 70 Hz sine sampled at 100 Hz: peak at 30 Hz');
xlabel('Frequency (Hz)'); ylabel('Amplitude'); grid on;

%% HOW TO AVOID ALIASING
%    Pass the signal through an anti-aliasing low-pass filter that
%    removes everything above fs/2 BEFORE sampling.
%
%% TRY YOURSELF
%  1. Predict the alias of 130 Hz when fs = 100 Hz, then check it.
%  2. Increase fs2 to 200 Hz: does the 70 Hz peak appear at 70 Hz?

%% =====================================================================
%  LOCAL FUNCTIONS (must stay at the end of the file)
%  =====================================================================
function fa = alias_frequency(f, fs)
    % Apparent frequency (Hz, between -fs/2 and fs/2) after sampling.
    fa = f - fs * round(f / fs);
end
