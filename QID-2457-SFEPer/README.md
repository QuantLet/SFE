<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEPer

Published in: Statistics of Financial Markets

Description: Computes time series plots for the time domain and the frequency domain, i.e. the periodogram

Keywords: time-series, spectral, filter, frequency, plot, spectral-decomposition, acf, PACF

See also: SFESignal, SFEFreqFilt, SFESpecSim, SFESpecWN, SFETsDecomp

Author: Dedy D. Prastyo, Elisabeth Bommes, Caroline Kleist

Submitted: Mon, May 09 2016 by Christoph Schult

Input: Data for the Southern Oscillation Index from the package astsa.

Output: Two plots for the acf and pacf of the Southern Oscillation Index. Furthermore one plot for the time and one for the frequency domain of the SOI.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-2457-SFEPer/ACFPACFTimeDomain.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-2457-SFEPer/Periodogram.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-2457-SFEPer/TimeDomain.png" alt="Image" />
</div>

## SFE6 · Testing short memory in DAX returns

The signed Lobato–Robinson (1998) test and Geweke–Porter-Hudak (1983) regressions use 5,579 daily DAX log returns from January 2005 through 21 December 2026. At m = 74 the estimated memory parameter is −0.119 for returns and 0.456 for absolute returns. The sensitivity plot compares five bandwidths with and without trimming the lowest five frequencies. The script reads a pinned Yahoo Finance mirror or accepts the local CSV path as its first argument.

Run [SFEPer_DAX.py](SFEPer_DAX.py) with `python3 SFEPer_DAX.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Testing short memory in DAX returns](SFEPer_test.png)](SFEPer_test.pdf)

[![Log-periodogram regression](SFEPer_regression.png)](SFEPer_regression.pdf)

[![Bandwidth and trimming](SFEPer_bandwidth.png)](SFEPer_bandwidth.pdf)

## SFE6 · Local Whittle estimation

Fit a power law to the first 74 periodogram ordinates of absolute DAX returns, then minimize the local Whittle objective for signed and absolute returns. The respective estimates are −0.121 and 0.448. The third figure varies the bandwidth. The pointwise 95% normal reference intervals use the asymptotic variance from Robinson (1995), Gaussian semiparametric estimation of long range dependence. They do not account for approximation bias or simultaneous comparisons. The sample contains 5,579 daily log returns from January 2005 through 21 December 2026. The script reads a pinned Yahoo Finance mirror or accepts the local CSV path as its first argument.

Run [SFEPer_Whittle.py](SFEPer_Whittle.py) with `python3 SFEPer_Whittle.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Local Whittle estimation](SFEPer_LW_spectrum.png)](SFEPer_LW_spectrum.pdf)

[![Profile objective](SFEPer_LW_profile.png)](SFEPer_LW_profile.pdf)

[![Bandwidth and uncertainty](SFEPer_LW_bandwidth.png)](SFEPer_LW_bandwidth.pdf)

## SFE6 · Estimates of the memory parameter

Estimate d by GPH and local Whittle (GSP) for absolute and squared returns. Red in Table 55 marks estimates at or above 0.5. The project compares pointwise normal tests at m = 40 for absolute (blue) and squared (red) returns. The common SFEclose sample provides 2,608 daily returns per series from closing prices spanning 7 May 2004 through 7 May 2014. The script reads the pinned SFEclose CSV or accepts its local path as the first argument.

Run [SFEPer_inference.py](SFEPer_inference.py) with `python3 SFEPer_inference.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[All 48 estimates, asymptotic standard errors and pointwise two-sided p-values](SFEPer_inference.csv)

[![Estimates of the memory parameter](SFEPer_estimates.png)](SFEPer_estimates.pdf)

[![Testing zero memory](SFEPer_project.png)](SFEPer_project.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
