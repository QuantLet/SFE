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

[15](SFE6_reference/slide_15.pdf) · [17](SFE6_reference/slide_17.pdf) · [18](SFE6_reference/slide_18.pdf) · [19](SFE6_reference/slide_19.pdf)

The verification step compares SHA-256 digests with those of the PDFs embedded in the December 2026 four-market deck, excluding only the PDF creation date. It exits with an error on a difference. The reference files are for visual comparison and are never used as plot inputs.

Tested on macOS with Helvetica Neue, Python 3.13.9, NumPy 2.1.3 and Matplotlib 3.10.6. Different fonts or library versions can change the PDF digest. Omit `--verify` to generate the figures without enforcing identical bytes.

```
Name of QuantLet: SFEfbmplot

Published in: Statistics of Financial Markets

Description: Plots the fractional Brownian motion with Hurst exponent H1=0.2 (top) and H2=0.8 (bottom).

Keywords: brownian-motion, fractional-brownian-motion, graphical representation, hurst-exponent, plot, process, simulation, stochastic, stochastic-process, time-series, wiener-process

See also: SFSbb, SFSbb

Author: Piotr Majer

Submitted: Thu, July 16 2015 by quantomas

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3378-SFEfbmplot/SFEfbmplot-1.png" alt="Image" />
</div>

## SFE6 · Self-similarity

Compare fractional Brownian motion densities before and after dividing the process by t^H. Simulate paths for H = 0.2 and 0.8 using Cholesky factors of the exact increment covariance matrices and the same Gaussian innovations.

Run [SFEfbmplot_scaling.py](SFEfbmplot_scaling.py) with `python3 SFEfbmplot_scaling.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Self-similarity](SFEfbmplot_scaling.png)](SFEfbmplot_scaling.pdf)

[![Fractional Brownian motion paths](SFEfbmplot_paths.png)](SFEfbmplot_paths.pdf)

## SFE6 · Fractional Brownian covariance

Plot the covariance with the level at time 1 and rescale the first quarter of the two paths from SFEfbmplot_scaling.py. Both scripts use identical standard normal draws. The rescaled process has the same law as the original.

Run [SFEfbmplot_zoom.py](SFEfbmplot_zoom.py) with `python3 SFEfbmplot_zoom.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Fractional Brownian covariance](SFEfbmplot_covariance.png)](SFEfbmplot_covariance.pdf)

[![Rescaling the first quarter](SFEfbmplot_zoom.png)](SFEfbmplot_zoom.pdf)
