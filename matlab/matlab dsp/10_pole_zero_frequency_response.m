%% =====================================================================
%  DSP 10: System analysis: poles, zeros, frequency response
%  =====================================================================
%  AIM: Study a discrete-time system from its difference equation.
%
%  THEORY
%    Difference equation:   y[n] - 0.9 y[n-1] = x[n] + x[n-1]
%    Transfer function:     H(z) = (1 + z^-1) / (1 - 0.9 z^-1)
%    Zeros: roots of the numerator.   Poles: roots of the denominator.
%    Frequency response:    H(e^{jw}) = H(z) at z = e^{jw}
%                           (walk around the unit circle)
%    Stability (causal system): all poles must lie INSIDE the unit circle.
%    Poles near the circle make peaks, zeros near the circle make dips.
%
%  Only core MATLAB is used here (freqz is replaced by a direct
%  evaluation of H on the unit circle), so no toolbox is needed.

clear; clc; close all;

b = [1 1];                               % numerator   coefficients
a = [1 -0.9];                            % denominator coefficients

%% 1. Poles and zeros
zeros_z = roots(b);
poles_z = roots(a);
disp('Zeros:'); disp(zeros_z');
disp('Poles:'); disp(poles_z');
fprintf('Stable? %d\n', all(abs(poles_z) < 1));

%% 2. Impulse response and step response
N = 40;
impulse = [1 zeros(1, N-1)];
h = filter(b, a, impulse);
s = filter(b, a, ones(1, N));
fprintf('First 5 impulse-response samples: %s\n', mat2str(round(h(1:5), 4)));
expected = 1.9 * 0.9 .^ (0:N-2);
fprintf('h[n] for n >= 1 should be 1.9 * 0.9^(n-1): %d\n', ...
        max(abs(h(2:end) - expected)) < 1e-10);

%% 3. Frequency response: evaluate H(z) on the unit circle
w = linspace(0, pi, 1024);               % rad/sample
z = exp(1j * w);
%  H(z) = (b0 + b1 z^-1 + ...) / (a0 + a1 z^-1 + ...)
num = zeros(size(z)); den = zeros(size(z));
for k = 1:length(b), num = num + b(k) * z.^(-(k-1)); end
for k = 1:length(a), den = den + a(k) * z.^(-(k-1)); end
H = num ./ den;

fprintf('\nGain at w = 0  : %.2f  (low-pass: = 2 / 0.1 = 20)\n', abs(H(1)));
fprintf('Gain at w = pi : %.4f (zero at z = -1 blocks it)\n', abs(H(end)));

%% 4. Plots
figure('Position', [100 100 900 800]);

% Pole-zero plot with the unit circle
subplot(2, 2, 1);
theta = linspace(0, 2*pi, 400);
plot(cos(theta), sin(theta), 'k'); hold on;
plot(real(zeros_z), imag(zeros_z), 'bo', 'MarkerSize', 10);
plot(real(poles_z), imag(poles_z), 'rx', 'MarkerSize', 10);
hold off; axis equal; grid on;
title('Pole-zero plot (o = zero, x = pole)');
xlabel('Real'); ylabel('Imaginary');

subplot(2, 2, 2);
stem(0:N-1, h, 'filled'); grid on;
title('Impulse response h[n]'); xlabel('n');

subplot(2, 2, 3);
plot(w/pi, 20*log10(abs(H) + 1e-12)); grid on;
title('Magnitude response');
xlabel('Normalised frequency (\times\pi rad/sample)'); ylabel('dB');

subplot(2, 2, 4);
plot(w/pi, unwrap(angle(H))); grid on;
title('Phase response');
xlabel('Normalised frequency (\times\pi rad/sample)'); ylabel('rad');

%% TRY YOURSELF
%  1. Change a to [1 -1.1]. Is the system still stable? Look at h[n].
%  2. Move the zero to z = 1: b = [1 -1]. What kind of filter results?
