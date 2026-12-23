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

[40](SFE6_reference/slide_40.pdf) · [41](SFE6_reference/slide_41.pdf) · [42](SFE6_reference/slide_42.pdf) · [43](SFE6_reference/slide_43.pdf) · [44](SFE6_reference/slide_44.pdf) · [45](SFE6_reference/slide_45.pdf) · [46](SFE6_reference/slide_46.pdf)

The verification step compares SHA-256 digests with those of the PDFs embedded in the December 2026 four-market deck, excluding only the PDF creation date. It exits with an error on a difference. The reference files are for visual comparison and are never used as plot inputs.

Tested on macOS with Helvetica Neue, Python 3.13.9, NumPy 2.1.3 and Matplotlib 3.10.6. Different fonts or library versions can change the PDF digest. Omit `--verify` to generate the figures without enforcing identical bytes.

```
Name of QuantLet: SFETimegarch

Published in: Statistics of Financial Markets

Description: Plots the time series of a GARCH(1,1) process.

Keywords: simulation, stochastic-process, process, time-series, plot, graphical representation, estimation, garch, autoregressive, process, stochastic, stochastic-process, volatility

See also: SFEtimewn, SFEtimedax

Author: Joanna Tomanek

Author[Python]: Justin Hellermann

Submitted: Tue, June 17 2014 by Thijs Benschop

Submitted[Python]: Thu, Aug 01 2019 by Justin Hellermann

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-1799-SFEtimegarch/SFETimegarch-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-1799-SFEtimegarch/SFEtimegarch_py.png" alt="Image" />
</div>

## SFE6 · GARCH volatility clusters

Simulate GARCH(1,1) with coefficients 0.02, 0.12 and 0.86 and plot shocks with conditional bands of plus and minus two standard deviations. Compare variance forecast gaps for persistence 0.98 and 1. The final plot compares ARCH weights for FIGARCH(0,0.4,0) and GARCH(1,1) with alpha = 0.4 and beta = 0.55. The fractional weights decay as k raised to −1.4. See Baillie, Bollerslev and Mikkelsen (1996).

Run [SFEtimegarch_memory.py](SFEtimegarch_memory.py) with `python3 SFEtimegarch_memory.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![GARCH volatility clusters](SFEtimegarch_clusters.png)](SFEtimegarch_clusters.pdf)

[![GARCH and IGARCH forecast gaps](SFEtimegarch_persistence.png)](SFEtimegarch_persistence.pdf)

[![FIGARCH and GARCH weights](SFEtimegarch_tail.png)](SFEtimegarch_tail.pdf)

## SFE6 · Cumulative FIGARCH weights

The FIGARCH(1,d,1) example compares cumulative weights at d = 0.2 and 0.4 with phi = 0.4 and beta = 0.2. The APARCH and FIAPARCH examples use power 2 and asymmetry 1/3. A shock of −3 then contributes four times as much as +3. For HYGARCH, the GARCH and FIGARCH filters share the same lag polynomials and the mixture assigns each half the weight. The code checks the fractional coefficients against a recurrence. See Baillie, Bollerslev and Mikkelsen (1996), Tse (1998) and Davidson (2004).

Run [SFEtimegarch_power.py](SFEtimegarch_power.py) with `python3 SFEtimegarch_power.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Cumulative FIGARCH weights](SFEtimegarch_mass.png)](SFEtimegarch_mass.pdf)

[![APARCH news curve](SFEtimegarch_news.png)](SFEtimegarch_news.pdf)

[![FIAPARCH contributions](SFEtimegarch_asymmetry.png)](SFEtimegarch_asymmetry.pdf)

[![HYGARCH mixture](SFEtimegarch_mixture.png)](SFEtimegarch_mixture.pdf)
