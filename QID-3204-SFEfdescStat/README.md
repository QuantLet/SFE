<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEfdescStat

Published in: Statistics of Financial Markets

Description: Produces descriptive statistics for daily log returns of FTSE 100 and DAX stocks: Bayer, Siemens and Volkswagen, for the period 3 January 2000 - 30 October 2006.

Keywords: 
- Ljung-Box
- asset
- dax
- descriptive-statistics
- financial
- ftse100
- index
- kurtosis
- log-returns
- returns
- skewness
- stock-price
- time-series

See also: SFEcomplogreturns

Author: 
- Katharina Sevecke
- Awdesch Melzer

Submitted: Wed, June 10 2015 by Lukas Borke

Datafiles: 
- BAYERlevel(03.01.00-30.10.06).txt
- FTSElevel(03.01.00-30.10.06).txt
- SIEMENSlevel(03.01.00-30.10.06).txt
- VWlevel(03.01.00-30.10.06).txt

Output: Descriptive statistics table with standard deviations, minimum and maximum values, skewness, kurtosis, Box-Pierce test (Ljung) statistics.

```

## SFE6 · Return diagnostics

Compute descriptive statistics, the Box–Pierce statistic for squared standardized returns and the V/S test at five Bartlett bandwidths. Red in Table 54 marks failure to reject short memory at 5%. The common SFEclose sample provides 2,608 daily returns per series from closing prices spanning 7 May 2004 through 7 May 2014. The script reads the pinned SFEclose CSV or accepts its local path as the first argument.

Run [SFEfdescStat_diagnostics.py](SFEfdescStat_diagnostics.py) with `python3 SFEfdescStat_diagnostics.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Return diagnostics](SFEfdescStat_statistics.png)](SFEfdescStat_statistics.pdf)

[![Rescaled variance tests](SFEfdescStat_rescaled.png)](SFEfdescStat_rescaled.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
