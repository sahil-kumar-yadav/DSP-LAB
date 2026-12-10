%% =====================================================================
%  DSP 07: DFT and FFT
%  =====================================================================
%  AIM: Compute the frequency content of a signal.
%
%  THEORY
%    DFT of N samples:   X[k] = sum_{n=0}^{N-1} x[n] e^{-j 2 pi k n / N}
%    Inverse DFT:        x[n] = (1/N) sum_{k=0}^{N-1} X[k] e^{+j 2 pi k n / N}
%
%    Bin k corresponds to the frequency  f_k = k * fs / N.
%    Frequency resolution = fs / N.
%    The FFT is just a FAST way to compute the DFT:
%    N^2 operations for the DFT, about N log2(N) for the FFT.
%    Parseval:  sum |x[n]|^2 = (1/N) sum |X[k]|^2

clear; clc; close all;

%% 1. Tiny example you can verify by hand: x = [1 2 3 4]
x_small = [1 2 3 4];
disp('DFT manual :'); disp(round(my_dft(x_small), 3));
disp('fft        :'); disp(round(fft(x_small), 3));
% By hand: X[0] = 10,  X[1] = -2+2j,  X[2] = -2,  X[3] = -2-2j

%% 2. Two-tone signal: 10 Hz (amplitude 1) + 25 Hz (amplitude 0.5)
fs = 100;
N  = 100;
n  = 0:N-1;
t  = n / fs;
x  = 1.0*sin(2*pi*10*t) + 0.5*sin(2*pi*25*t);

X_manual = my_dft(x);
X_fft    = fft(x);
fprintf('\nManual DFT equals FFT?    %d\n', max(abs(X_manual - X_fft)) < 1e-9);

x_back = real(ifft(X_fft));
fprintf('Inverse FFT recovers x?   %d\n', max(abs(x - x_back)) < 1e-9);

e_time = sum(abs(x).^2);
e_freq = sum(abs(X_fft).^2) / N;
fprintf('Parseval: time energy = %.4f, freq energy = %.4f\n', e_time, e_freq);

%% 3. Speed comparison
x_big = randn(1, 512);
tic; my_dft(x_big); t_dft = toc;
tic; fft(x_big);    t_fft = toc;
fprintf('\nN = 512: DFT loop %.4f s, FFT %.6f s\n', t_dft, t_fft);

%% 4. Spectrum plots
%  Divide by N to get amplitude, multiply by 2 for the single-sided
%  spectrum (positive frequencies only).
freqs = (0:N-1) * fs / N;
mag = abs(X_fft) / N;
half = 1:N/2;                            % first half = positive frequencies
mag_single = 2 * mag(half);
f_single = freqs(half);

for k = 1:length(half)
    if mag_single(k) > 0.1
        fprintf('Peak at %.0f Hz, amplitude %.2f\n', f_single(k), mag_single(k));
    end
end

figure('Position', [100 100 800 800]);
subplot(3, 1, 1); plot(t, x);
title('x(t) = sin(2 pi 10 t) + 0.5 sin(2 pi 25 t)'); xlabel('Time (s)');
subplot(3, 1, 2); stem(freqs, mag, 'filled');
title('Two-sided magnitude spectrum |X[k]| / N'); xlabel('Frequency (Hz)');
subplot(3, 1, 3); stem(f_single, mag_single, 'filled');
title('Single-sided amplitude spectrum'); xlabel('Frequency (Hz)');
for k = 1:3
    subplot(3, 1, k); grid on;
end

%% 5. Spectral leakage: frequency NOT on a bin (10.5 Hz, N = 100)
x_leak = sin(2*pi*10.5*t);
w = 0.5 * (1 - cos(2*pi*(0:N-1)/(N-1)));  % Hann window written by hand
A_leak = 2 * abs(fft(x_leak)) / N;
A_win  = 2 * abs(fft(x_leak .* w)) / N;
mag_leak = A_leak(half);
mag_win  = A_win(half);
mag_win  = mag_win / max(mag_win) * max(mag_leak);  % compare shapes

figure;
plot(f_single, mag_leak, 'o-'); hold on;
plot(f_single, mag_win, 's-'); hold off;
title('Spectral leakage for a 10.5 Hz sine');
xlabel('Frequency (Hz)'); ylabel('Amplitude');
legend('rectangular (no window)', 'Hann window (rescaled)');
grid on;

%% TRY YOURSELF
%  1. Change N to 200. What happens to the frequency resolution fs/N?
%  2. Use fs = 40 Hz with the same 25 Hz tone and explain the peak.

%% =====================================================================
%  LOCAL FUNCTIONS (must stay at the end of the file)
%  =====================================================================
function X = my_dft(x)
    % DFT from the definition, with two loops.
    N = length(x);
    X = zeros(1, N);
    for k = 0:N-1
        for n = 0:N-1
            X(k+1) = X(k+1) + x(n+1) * exp(-1j*2*pi*k*n/N);
        end
    end
end
