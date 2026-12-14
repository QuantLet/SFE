#!/usr/bin/env python3
"""SFEfgnacf: fractional Gaussian noise and its autocorrelation function.

Python version of the QuantLet by Piotr Majer and Marius Sterling.
Run with NumPy and Matplotlib installed. The output is saved beside this file.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator

N = 1000
HURST = (0.2, 0.8)
MAX_LAG = 60
SEED = 20261214
OUTPUT = Path(__file__).with_name("SFEfgnacf_py.png")
BLUE, RED = "#0B4574", "#D9374C"


def fgn_acf(h, max_lag):
    """Autocorrelations of unit increments of fractional Brownian motion."""
    if not 0 < h < 1:
        raise ValueError("The Hurst exponent must lie in (0, 1).")
    k = np.arange(max_lag + 1, dtype=float)
    p = 2 * h
    return 0.5 * ((k + 1)**p - 2 * k**p + np.abs(k - 1)**p)


def simulate_fgn(n, h, rng):
    """Simulate n unit-variance fGn observations by circulant embedding."""
    # The first n rows and columns of this circulant covariance give the
    # desired Toeplitz covariance. The FFT diagonalizes the larger matrix.
    if n < 1:
        raise ValueError("The sample size must be positive.")
    rho = fgn_acf(h, n)
    row = np.concatenate((rho, rho[-2:0:-1]))
    eigenvalues = np.fft.rfft(row).real
    if eigenvalues.min() < -1e-12 * eigenvalues.max():
        raise ValueError("The circulant embedding has a negative eigenvalue.")

    # Apply the covariance square root to real, independent N(0,1) draws.
    noise = rng.standard_normal(2 * n)
    spectrum = np.sqrt(np.maximum(eigenvalues, 0)) * np.fft.rfft(noise)
    return np.fft.irfft(spectrum, n=2 * n)[:n]


def sample_acf(x, max_lag):
    """Mean-corrected ACF, with the same denominator at all lags as R's acf."""
    if not 0 <= max_lag < len(x):
        raise ValueError("Require 0 <= max_lag < the sample size.")
    centered = x - np.mean(x)
    energy = centered @ centered
    if energy == 0:
        raise ValueError("The ACF is undefined for a constant series.")
    return np.array([centered[k:] @ centered[:len(x) - k] / energy
                     for k in range(max_lag + 1)])


def main():
    rng = np.random.default_rng(SEED)
    time = np.arange(1, N + 1)
    lags = np.arange(MAX_LAG + 1)
    bound = 1.96 / np.sqrt(N)
    fig, axes = plt.subplots(2, 2, figsize=(15, 9), sharey="row")
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.18, top=0.92,
                        wspace=0.13, hspace=0.36)

    for h, (path, acf) in zip(HURST, axes.T):
        x = simulate_fgn(N, h, rng)
        path.set_title(rf"$H = {h}$", fontsize=24, pad=12)
        path.plot(time, x, color=BLUE, linewidth=1.15)
        path.set(xlim=(0, N), xlabel=r"Time $t$")

        acf.axhline(0, color="0.3", linewidth=1)
        for y in (-bound, bound):
            reference = acf.axhline(y, color="0.48", linestyle="--", linewidth=1.5)
        stems = acf.vlines(lags, 0, sample_acf(x, MAX_LAG), color=BLUE, linewidth=2.3)
        theory, = acf.plot(lags, fgn_acf(h, MAX_LAG), "o", color=RED, markersize=4.5)
        acf.set(xlim=(-1, MAX_LAG + 1), xlabel=r"Lag $k$")

    axes[0, 0].set_ylabel(r"$X_t$")
    axes[1, 0].set_ylabel("Autocorrelation")
    axes[1, 0].yaxis.set_major_locator(MultipleLocator(0.2))
    for ax in axes.flat:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=17)
        ax.xaxis.label.set_size(18)
        ax.yaxis.label.set_size(18)
        ax.grid(False)

    fig.legend([stems, theory, reference],
               ["Sample ACF", "Theoretical ACF", "95% white-noise limits"],
               loc="lower center", ncol=3, frameon=False, fontsize=17)
    fig.savefig(OUTPUT, dpi=180, transparent=True)
    print(f"Saved {OUTPUT}")
    if plt.isinteractive():
        plt.show()
    else:
        plt.close(fig)


if __name__ == "__main__":
    main()
