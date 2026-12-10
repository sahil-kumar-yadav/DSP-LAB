%% =====================================================================
%  DSP 01: Basic signal generation
%  =====================================================================
%  AIM: Generate and plot the standard discrete-time signals.
%
%  THEORY (in short)
%    Unit impulse : delta[n] = 1 for n = 0, else 0
%    Unit step    : u[n]     = 1 for n >= 0, else 0
%    Unit ramp    : r[n]     = n for n >= 0, else 0
%    Exponential  : x[n]     = a^n
%    Sinusoid     : x[n]     = A sin(2*pi*f*n/fs)

clear; clc; close all;

n = -5:10;                               % sample index -5 ... 10

impulse = double(n == 0);                % 1 only where n == 0
step    = double(n >= 0);                % 1 where n >= 0
ramp    = n .* (n >= 0);                 % n where n >= 0, else 0
n_expo  = 0:10;
expo    = 0.8 .^ n_expo;                 % decaying exponential

fs = 20;                                 % samples per second
f  = 2;                                  % Hz
n_sin = 0:39;
sinus = sin(2*pi*f*n_sin/fs);
cosin = cos(2*pi*f*n_sin/fs);

figure('Position', [100 100 900 800]);

subplot(3, 2, 1); stem(n, impulse, 'filled');
title('Unit impulse  \delta[n]');

subplot(3, 2, 2); stem(n, step, 'filled');
title('Unit step  u[n]');

subplot(3, 2, 3); stem(n, ramp, 'filled');
title('Unit ramp  r[n]');

subplot(3, 2, 4); stem(n_expo, expo, 'filled');
title('Exponential  0.8^n');

subplot(3, 2, 5); stem(n_sin, sinus, 'filled');
title('Sinusoid, f = 2 Hz, fs = 20 Hz');

subplot(3, 2, 6); stem(n_sin, cosin, 'filled');
title('Cosine, f = 2 Hz, fs = 20 Hz');

for k = 1:6
    subplot(3, 2, k);
    xlabel('n'); ylabel('x[n]'); grid on;
end

%% TRY YOURSELF
%  1. Plot the shifted impulse delta[n-3] and the shifted step u[n+2].
%  2. Generate a square wave using sign(sin(...)).
