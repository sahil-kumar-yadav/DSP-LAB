%% =====================================================================
%  DSP 09: IIR filter design (Butterworth)
%  =====================================================================
%  AIM: Design a Butterworth low-pass IIR filter and apply it.
%
%  THEORY
%    An IIR filter uses feedback (past outputs):
%        y[n] = sum b[k] x[n-k]  -  sum a[k] y[n-k]
%        H(z) = B(z) / A(z)
%    Butterworth magnitude response (analog prototype):
%        |H(f)|^2 = 1 / (1 + (f/fc)^(2 N))
%    It is maximally flat in the pass band and drops about -3 dB at fc.
%    Compared with FIR: much fewer coefficients for the same sharpness,
%    but non-linear phase and stability must be checked (poles inside
%    the unit circle).
%
%  Needs the Signal Processing Toolbox (butter, freqz, filtfilt).

clear; clc; close all;

fs = 1000;
fc = 100;
order = 4;

%% 1. Design: returns numerator b and denominator a
%  The cut-off is normalised to fs/2 (value between 0 and 1).
[b, a] = butter(order, fc / (fs/2), 'low');
disp('b ='); disp(round(b, 5));
disp('a ='); disp(round(a, 5));

poles = roots(a);
disp('Pole magnitudes:'); disp(round(abs(poles)', 3));
fprintf('Stable (all poles inside unit circle)? %d\n', all(abs(poles) < 1));

%% 2. Frequency response
[H, w] = freqz(b, a, 2048, fs);          % w in Hz
mag_db = 20 * log10(abs(H) + 1e-12);
[~, i1] = min(abs(w - fc));
[~, i2] = min(abs(w - 300));
fprintf('\nGain at fc = %d Hz : %.2f dB (theory: -3.01 dB)\n', fc, mag_db(i1));
fprintf('Gain at 300 Hz   : %.1f dB\n', mag_db(i2));

%% 3. Filter a signal
t = 0:1/fs:0.5-1/fs;
wanted = sin(2*pi*30*t);
x = wanted + 0.7 * sin(2*pi*300*t);

y      = filter(b, a, x);                % causal, adds phase delay
y_zero = filtfilt(b, a, x);              % forward + backward: zero phase

%% 4. Compare different orders
figure;
hold on;
for N = [1 2 4 8]
    [bN, aN] = butter(N, fc / (fs/2));
    [HN, wN] = freqz(bN, aN, 2048, fs);
    plot(wN, 20 * log10(abs(HN) + 1e-12));
end
xline(fc, 'k--');
hold off;
ylim([-80 5]);
title('Butterworth low-pass: higher order = sharper roll-off');
xlabel('Frequency (Hz)'); ylabel('Magnitude (dB)');
legend('order 1', 'order 2', 'order 4', 'order 8');
grid on;

%% 5. Main plots
figure('Position', [100 100 800 850]);
subplot(3, 1, 1);
plot(w, mag_db); hold on; xline(fc, 'r--'); hold off;
ylim([-80 5]);
title(sprintf('Butterworth order %d, fc = %d Hz', order, fc));
xlabel('Frequency (Hz)'); ylabel('Magnitude (dB)');

subplot(3, 1, 2);
plot(t, x, 'Color', [0.7 0.7 0.7]); hold on;
plot(t, y, 'r'); plot(t, wanted, 'b--'); hold off;
legend('input (30 Hz + 300 Hz)', 'filter (causal)', 'wanted 30 Hz');
title('Causal filtering: output is slightly delayed');

subplot(3, 1, 3);
plot(t, wanted, 'b--'); hold on; plot(t, y_zero, 'g'); hold off;
legend('wanted 30 Hz', 'filtfilt (zero phase)');
title('Zero-phase filtering: no delay');
xlabel('Time (s)');

for k = 1:3
    subplot(3, 1, k); grid on;
end

%% TRY YOURSELF
%  1. Design a high-pass filter: butter(4, fc/(fs/2), 'high')
%  2. Design a band-pass between 80 and 120 Hz:
%     butter(4, [80 120]/(fs/2), 'bandpass')   (this gives an 8th-order filter)
