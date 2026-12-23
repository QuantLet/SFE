<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## SFE6 · Chapter 14

Daily DAX log returns in percent from 2 January 2018 to 21 December 2026.

Run `python SFEDAXlogreturns.py` with NumPy and Matplotlib. The script reads a [fixed Yahoo Finance ^GDAXI snapshot](https://github.com/achl0902-web/back-testing/blob/1299711f0c0449f0dd10d70bc22285e90e72384e/qld/data/macro/Y_GDAXI.csv) and uses 2,279 adjusted closes from 2 January 2018 through 21 December 2026. For offline use, pass the path to the downloaded CSV as the first argument.

[![SFEDAXlogreturns_SFE6](SFEDAXlogreturns_SFE6.png)](SFEDAXlogreturns_SFE6.pdf)

The figures have transparent backgrounds. Click a figure for its PDF.



```
Name of QuantLet: SFEDAXlogreturns

Published in: Statistics of Financial Markets

Description: plots the DAX daily log-returns from 10.05.2004 to 07.05.2014 toghether with the normal density for the log-returns of the last four years of the time series.

Keywords: log-returns, density, normal, time-series, plot

Author: Derrick Kanngiesser and Piedad Castro

Submitted: Fri, July 01 2016 by Piedad Castro

Datafile: 2004-2014_dax_ftse.csv

Input: The datafile contains daily price data from 07.05.2004 to 07.05.2014 for selected companies which are part of DAX30 and FTSE100 as well as the corresponding index data. This code makes only use of the date and DAX variables.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3125-SFEDAXlogreturns/SFEDAXlogreturns_matlab.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3125-SFEDAXlogreturns/SFEDAXlogreturns_r.png" alt="Image" />
</div>

## SFE6 · DAX since 2005

Daily DAX levels and 5,579 log returns from January 2005 through 21 December 2026. Red marks the 43 absolute returns above 5%.

Run [`SFEDAXlogreturns_2005.py`](SFEDAXlogreturns_2005.py) with Python 3, NumPy and Matplotlib. The script reads a fixed Yahoo Finance ^GDAXI snapshot or accepts a local date,value CSV as its first argument. Select the transparent PNG below for the vector PDF.

[![DAX since 2005](SFEDAXlogreturns_2005.png)](SFEDAXlogreturns_2005.pdf)

## SFE6 · Hurst project with absolute DAX returns

Estimate H from the log variance of nonoverlapping block averages of absolute DAX log returns versus log block length. Use 1, 2, 4, 8, 16, 32 and 64 trading days, discarding incomplete final blocks. Compare the observed series with the pointwise median of 500 random permutations. The slope estimates are descriptive and cannot establish long memory on their own. The script reads the fixed Yahoo Finance ^GDAXI snapshot for 3 January 2005 through 21 December 2026 or accepts a local date,value CSV as its first argument.

Run [SFEDAXlogreturns_hurst.py](SFEDAXlogreturns_hurst.py) with `python3 SFEDAXlogreturns_hurst.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Hurst project with absolute DAX returns](SFEDAXlogreturns_hurst.png)](SFEDAXlogreturns_hurst.pdf)

## SFE6 · Rescaled variance of DAX returns

The rescaled variance test of Giraitis et al. (2003), https://doi.org/10.1016/S0304-4076(02)00197-5, compares daily DAX log returns and their absolute values over 2005–2026. For absolute returns the statistic exceeds the asymptotic 5% threshold at bandwidth 20 and falls below it at 100. The script reads a pinned Yahoo Finance data mirror or accepts the local CSV path as its first argument.

Run [SFEDAXlogreturns_vs.py](SFEDAXlogreturns_vs.py) with `python3 SFEDAXlogreturns_vs.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Rescaled variance of DAX returns](SFEDAXlogreturns_vs.png)](SFEDAXlogreturns_vs.pdf)

## SFE6 · Persistence in DAX return magnitudes

Compare the first 100 autocorrelations of DAX returns and absolute returns. A persistent magnitude series motivates models of conditional volatility. This plot alone cannot identify a particular model. The sample contains 5,579 daily log returns from January 2005 through 21 December 2026. The script reads a pinned Yahoo Finance mirror or accepts the local CSV path as its first argument.

Run [SFEDAXlogreturns_memory.py](SFEDAXlogreturns_memory.py) with `python3 SFEDAXlogreturns_memory.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Persistence in DAX return magnitudes](SFEDAXlogreturns_memory.png)](SFEDAXlogreturns_memory.pdf)
