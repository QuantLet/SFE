<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFECondVola

Published in: Statistics of Financial Markets

Description: Plots conditional volatility forecasts for log-returns of FTSE and DAX stocks (Bayer, Siemens and Volkswagen) based on the Fractional Integrated Asymmetric Power ARCH (FIAPARCH, blue) model and the Hyperbolic-GARCH (HYGARCH, red) model.

Keywords: 
- arch
- asset
- data visualization
- dax
- descriptive-statistics
- financial
- forecast
- ftse100
- garch
- graphical representation
- index
- log-returns
- plot
- process
- returns
- simulation
- stochastic
- stochastic-process
- stock-price
- time-series
- volatility

Author: Awdesch Melzer

Author[Matlab]: Julius Mungo

Submitted: Thu, July 16 2015 by quantomas

Submitted[Matlab]: Tue, May 17 2016 by Christoph Schult

Datafiles: 
- ConVola(FIAPARCH)bayer.txt
- ConVola(FIAPARCH)ftse.txt
- ConVola(FIAPARCH)siemens.txt
- ConVola(FIAPARCH)vw.txt
- ConVola(HYGARCH)bayer.txt
- ConVola(HYGARCH)ftse.txt
- ConVola(HYGARCH)siemens.txt
- ConVola(HYGARCH)vw.txt

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3374-SFECondVola/SFECondVola.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3374-SFECondVola/SFECondVola_m.png" alt="Image" />
</div>

## SFE6 · Conditional volatility forecasts

Plot all eight archived forecast series on their original observation indices, including the full Bayer peak. There are 1,715 paired observations for the FTSE 100 and 1,770 per stock. FIAPARCH is blue and HYGARCH is red. Correlations measure agreement. Accuracy requires a realized target.

Run [`SFECondVola_compare.py`](SFECondVola_compare.py) with `python3 SFECondVola_compare.py` in this folder using NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Archived forecasts, FIAPARCH in blue and HYGARCH in red](SFECondVola_paths.png)](SFECondVola_paths.pdf)

[![Pearson correlation of paired forecasts](SFECondVola_agreement.png)](SFECondVola_agreement.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
