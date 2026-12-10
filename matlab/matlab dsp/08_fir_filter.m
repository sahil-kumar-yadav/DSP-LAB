%% =====================================================================
%  DSP 08: FIR filter design (window method)
%  =====================================================================
%  AIM: Design a low-pass FIR filter and use it to remove noise.
%
%  THEORY
%    An FIR filter has a finite impulse response h[n]:
%        y[n] = sum_{k=0}^{M-1} h[k] x[n-k]
%    Window method: take the ideal low-pass impulse response (a sinc),
%    cut it to M taps and multiply by a window (Hamming, Hann...) to
%    reduce ripples.
%    Properties: always stable, can have exactly linear phase, delay of
%    (M - 1)/2 samples for a symmetric filter.
%
%  Needs the Signal Processing Toolbox (fir1, freqz).

clear; clc; close all;

fs = 1000;                               % sampling frequency (Hz)
fc = 100;                                % cut-off frequency (Hz)
M  = 51;                                 % number of taps (odd)

%% 1. Design the filter
%  fir1 takes ORDER = M-1 and a cut-off normalised to fs/2 (0 ... 1).
h = fir1(M - 1, fc / (fs/2), hamming(M));
fprintf('Number of taps          : %d\n', length(h));
fprintf('Symmetric (linear phase): %d\n', max(abs(h - fliplr(h))) < 1e-12);
fprintf('DC gain (sum of taps)   : %.4f (should be 1)\n', sum(h));
fprintf('Delay                   : %d samples = %.1f ms\n', (M-1)/2, (M-1)/2/fs*1000);

%% 2. Frequency response
[H, w] = freqz(h, 1, 2048, fs);          % w comes out in Hz
mag_db = 20 * log10(abs(H) + 1e-12);
phase  = unwrap(angle(H));

[~, i1] = min(abs(w - fc));
[~, i2] = min(abs(w - 300));
fprintf('Gain at cut-off %d Hz    : %.1f dB (about -6 dB)\n', fc, mag_db(i1));
fprintf('Gain at 300 Hz           : %.1f dB\n', mag_db(i2));

%% 3. Filter a noisy signal: 50 Hz wanted, 300 Hz unwanted
t = 0:1/fs:0.5-1/fs;
wanted   = sin(2*pi*50*t);
unwanted = 0.7 * sin(2*pi*300*t);
x = wanted + unwanted;
y = filter(h, 1, x);                     % FIR: denominator is just 1

%% 4. Plots
figure('Position', [100 100 800 950]);
subplot(4, 1, 1); stem(0:M-1, h, 'filled');
title('Impulse response h[n]'); xlabel('n');

subplot(4, 1, 2); plot(w, mag_db); hold on;
xline(fc, 'r--'); hold off; ylim([-100 5]);
title('Magnitude response (dB)'); xlabel('Frequency (Hz)');

subplot(4, 1, 3); plot(w, phase);
title('Phase response (straight line = linear phase)'); xlabel('Frequency (Hz)');

subplot(4, 1, 4);
plot(t, x, 'Color', [0.7 0.7 0.7]); hold on;
plot(t, y, 'r'); plot(t, wanted, 'b--'); hold off;
legend('input (50 Hz + 300 Hz)', 'filtered output', 'wanted 50 Hz');
title('Filtering (output is delayed by 25 samples)'); xlabel('Time (s)');

for k = 1:4
    subplot(4, 1, k); grid on;
end

%% TRY YOURSELF
%  1. Increase M to 101. How does the transition band change?
%  2. Make a high-pass filter: fir1(M-1, fc/(fs/2), 'high', hamming(M))
%  3. Try rectwin(M) instead of hamming(M) and compare stop-band attenuation.
