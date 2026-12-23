<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## Reproduce the Keynote graphics for SFE6 Chapter 14

Run [SFE6_slides.py](SFE6_slides.py) from a checkout of this folder with the adjacent Python modules and [QuantLet logo](SFE6_QuantLet.png).

```bash
python3 SFE6_slides.py --verify
```

The script computes the plots and writes transparent PDF and PNG files in `SFE6_figures/`. Each PDF is the 900 × 640 point graphic layer, including its labels and footer. Keynote provides separate editable equations, bullets and slide titles. The standalone examples below have their own dimensions.

**Reference PDFs by Keynote navigator number** (the cover is slide 1, hidden slides are skipped)

[16](SFE6_reference/slide_16.pdf) · [20](SFE6_reference/slide_20.pdf) · [22](SFE6_reference/slide_22.pdf) · [23](SFE6_reference/slide_23.pdf) · [24](SFE6_reference/slide_24.pdf)

[Figure 81](SFE6_reference/figure_81.png) is on the hidden slide after 23 in the QL-checked edition. The script also regenerates that TIFF and PNG using the simulation in SFEfgnacf.py with 500 observations and seed 20261223. It checks the TIFF's decoded RGBA pixels separately. The earlier archival image is not the reference.

The verification step compares SHA-256 digests with those of the PDFs embedded in the December 2026 four-market deck, excluding only the PDF creation date. It exits with an error on a difference. The reference files are for visual comparison and are never used as plot inputs.

Tested on macOS with Helvetica Neue, Python 3.13.9, NumPy 2.1.3 and Matplotlib 3.10.6. Different fonts or library versions can change the PDF digest. Omit `--verify` to generate the figures without enforcing identical bytes.

```
Name of QuantLet: SFEfgnacf

Published in: Statistics of Financial Markets

Description: Produces plots and autocorrelation functions of fractional Gaussian noise with 2 different Hurst parameters.

Keywords: acf, autocorrelation, discrete, graphical representation, plot, process, simulation, stationary, stochastic, stochastic-process, time-series, fractional gaussian noise, fractional-brownian-motion, hurst-exponent

See also: SFEacfar1, SFEacfar2, SFEacfma1, SFEacfma2, SFEpacfar2, SFEpacfma2

Author: Piotr Majer, Marius Sterling

Author[Python]: Wolfgang K. Härdle

Submitted: Fri, June 13 2014 by Philipp Gschoepf

Submitted[Python]: Mon, December 14 2026

```

## Python

Run [SFEfgnacf.py](SFEfgnacf.py) from this directory with NumPy and Matplotlib installed.

```bash
python3 SFEfgnacf.py
```

The script simulates 1,000 observations for each Hurst exponent using circulant embedding and a fixed seed. It saves the transparent figure below as `SFEfgnacf_py.png`. Change `SEED` to generate new paths.

![Two simulated paths with sample and theoretical autocorrelations for H = 0.2 and H = 0.8](SFEfgnacf_py.png)

For $H = 0.2$, successive increments tend to reverse direction. For $H = 0.8$, the theoretical autocorrelation decays as $\rho(k) \sim 0.48 k^{-0.4}$. The sum of these correlations diverges, which gives the process long memory. The dashed lines show approximate pointwise 95% limits under white noise.

## Original R output

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-1137-SFEfgnacf/SFEfgnacf-1.png" alt="Original R simulation and sample autocorrelations" />
</div>

## SFE6 · Increment correlations

Plot the exact fractional Gaussian noise autocorrelation at lags 1–20 for H = 0.2, 0.5 and 0.8. Check the sign in each regime.

Run [SFEfgnacf_dependence.py](SFEfgnacf_dependence.py) with `python3 SFEfgnacf_dependence.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Increment correlations](SFEfgnacf_dependence.png)](SFEfgnacf_dependence.pdf)

## SFE6 · Block variance and the Hurst exponent

Compare the variance of block means for three Hurst exponents. Verify the power law by summing the exact increment correlations. Recover the first 128 unit-variance increments from each simulated fractional Brownian path.

Run [SFEfgnacf_blocks.py](SFEfgnacf_blocks.py) with `python3 SFEfgnacf_blocks.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Block variance and the Hurst exponent](SFEfgnacf_blocks.png)](SFEfgnacf_blocks.pdf)

[![Fractional Gaussian increments](SFEfgnacf_increments.png)](SFEfgnacf_increments.pdf)

## SFE6 · Fractional Gaussian noise

The autocorrelation of fractional Gaussian noise decays with exponent 2H − 2. Compare the absolute correlations on logarithmic axes and the sample and theoretical ACFs for 512 increments at H = 0.2 and 0.8.

Run [SFEfgnacf_tail.py](SFEfgnacf_tail.py) with `python3 SFEfgnacf_tail.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Fractional Gaussian noise](SFEfgnacf_tail.png)](SFEfgnacf_tail.pdf)

[![Sample and theoretical correlations](SFEfgnacf_sample.png)](SFEfgnacf_sample.pdf)
