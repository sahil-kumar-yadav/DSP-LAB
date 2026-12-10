%% =====================================================================
%  DSP 06: Auto-correlation and cross-correlation
%  =====================================================================
%  AIM: Measure the similarity between signals and find a time delay.
%
%  THEORY
%    Cross-correlation:  r_xy[l] = sum over n of  x[n] * y[n - l]
%    Auto-correlation :  r_xx[l] = same formula with y = x
%
%    l is the LAG (shift). The lag with the largest value tells where
%    the two signals match best.
%    Properties: r_xx is symmetric, and its peak is at l = 0 where it
%    equals the signal energy.
%    Correlation is the same as convolution of x with a FLIPPED y.
%    Here we use  conv(x, fliplr(y))  so no toolbox is needed
%    (the toolbox function xcorr gives the same answer).

clear; clc; close all;

fs = 1000;
t = 0:1/fs:0.5-1/fs;
N = length(t);
lags = -(N-1):(N-1);                     % lag axis for the full result
center = N;                              % index of lag 0 (MATLAB starts at 1)

%% 1. Auto-correlation of a noisy sine reveals its period
rng(2);
f = 20;                                  % Hz  -> period = 50 samples
s = sin(2*pi*f*t) + 0.5 * randn(size(t));
r_ss = conv(s, fliplr(s));

[~, imax] = max(r_ss);
fprintf('Auto-correlation peak at lag 0 : %d\n', lags(imax));
fprintf('Energy of s[n]                 : %.2f\n', sum(s.^2));
fprintf('r_ss[0]                        : %.2f (equal to the energy)\n', r_ss(center));
fprintf('Symmetric?                     : %d\n', ...
        max(abs(r_ss - fliplr(r_ss))) < 1e-8);

% Highest peak on the positive side (after lag 10) gives the period
pos = r_ss(center + 10 : center + 100);
[~, ip] = max(pos);
period = ip + 9;
fprintf('Detected period  : %d samples = %.0f ms -> %.1f Hz (true: %d Hz)\n', ...
        period, period / fs * 1000, fs / period, f);

%% 2. Cross-correlation finds the delay between two signals
pulse = zeros(1, N);
pulse(51:80) = 0.5*(1 - cos(2*pi*(0:29)/29));   % a smooth (Hann-shaped) pulse
delay = 120;                             % samples
delayed = circshift(pulse, delay);       % same pulse, 120 samples later
delayed = delayed + 0.05 * randn(1, N);  % add a little noise

r_xy = conv(delayed, fliplr(pulse));
[~, imax2] = max(r_xy);
est = lags(imax2);
fprintf('\nTrue delay: %d samples, estimated from peak: %d samples\n', delay, est);

%% 3. Plots
figure('Position', [100 100 800 900]);
subplot(4, 1, 1); plot(t, s);             title('Noisy sine s[n]');
xlabel('Time (s)');
subplot(4, 1, 2); plot(lags, r_ss);       title('Auto-correlation of s[n]');
xlabel('Lag (samples)');
subplot(4, 1, 3); plot(pulse); hold on; plot(delayed); hold off;
legend('original pulse', 'delayed + noise'); title('Two signals');
xlabel('n');
subplot(4, 1, 4); plot(lags, r_xy); hold on;
xline(est, 'r--'); hold off;
title(sprintf('Cross-correlation: peak at lag %d', est));
xlabel('Lag (samples)');
for k = 1:4
    subplot(4, 1, k); grid on;
end

%% APPLICATIONS: radar/sonar range finding, GPS, detecting a repeating
%  pattern in noise, pitch detection in speech.
%
%% TRY YOURSELF
%  1. Change delay to 200 and check the estimate.
%  2. Cross-correlate a sine with a cosine of the same frequency. Where
%     is the peak?
