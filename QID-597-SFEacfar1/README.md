<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## SFE6 · Long memory, slide 6

Compare cumulative absolute autocorrelations for an AR(1) process and a power law with the same lag-one correlation.

Run [SFEacfar1_sums.py](SFEacfar1_sums.py) with `python3 SFEacfar1_sums.py` in this folder. NumPy and Matplotlib are required. Each transparent PNG below links to its vector PDF.

[![Cumulative absolute autocorrelations](SFEacfar1_sums.png)](SFEacfar1_sums.pdf)


## SFE6 · Chapter 14

AR(1) and power-law autocorrelations with identical lag-one values. The simulation also compares AR coefficients of 0.9 and −0.9.

Run `python SFEacfar1.py` with NumPy and Matplotlib and statsmodels. The AR(1) ACF is geometric. The comparison curve (1 + k)^(−0.4) has a divergent sum.

[![SFEacfar1_decay](SFEacfar1_decay.png)](SFEacfar1_decay.pdf)

The figures have transparent backgrounds. Click a figure for its PDF.



```
Name of QuantLet: SFEacfar1

Published in: Statistics of Financial Markets

Description: Plots the autocorrelation function of an AR(1) (autoregressive) process.

Keywords: acf, autocorrelation, autoregressive, discrete, graphical representation, linear, plot, process, simulation, stationary, stochastic, stochastic-process, time-series

See also: SFEacfar2, SFEacfma1, SFEacfma2, SFEpacfar2, SFEpacfma2, SFEfgnacf

Author: Joanna Tomanek, WK Härdle

Author[Python]: Justin Hellermann

Submitted: Fri, June 13 2014 by Felix Jung, 20190704 changes by WKH

Submitted[Python]: Thu 01 2019 by Justin Hellermann

Input: 
- a : alpha value
- lag : lag value

Example: 
- 1: a=0.9, lag=30
- 2: a=-0.9, lag=30

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-597-SFEacfar1/SFEacfar1-1_m.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-597-SFEacfar1/SFEacfar1-2_m.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-597-SFEacfar1/SFEacfar1_1-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-597-SFEacfar1/SFEacfar1_2-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-597-SFEacfar1/SFEacfar1_py.png" alt="Image" />
</div>

