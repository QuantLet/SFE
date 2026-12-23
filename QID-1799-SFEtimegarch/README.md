<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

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
