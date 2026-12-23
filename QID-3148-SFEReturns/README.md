<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEReturns

Published in: Statistics of Financial Markets

Description: Computes the first order auto correlation of the returns, squared returns and absolute returns as well as the skewness, kurtosis and Jarque-Bera test statistic for German blue chips, 1974 - 1996.

Keywords: 
- autocorrelation
- blue chips
- correlation
- dax
- descriptive-statistics
- financial
- jarque-bera-test
- kurtosis
- log-returns
- returns
- skewness
- statistics
- test

Author: Joanna Tomanek, Andrija Mihoci, Justin Hellermann

Submitted: Tue, Jan 12 2021 by Maria Culjak

Input[m]: 
- Params: a, b, sigma
- X: yields of the US 3 month treasury bill

Output[m]: Value of the log-likelihood function in Vasicek model.

Datafiles[r]: sfm_pri.dat

Datafiles[m]: FTSE_DAX.dat

Datafiles[py]: sfm_pri.dat

```

## SFE6 · Returns and squared returns

The SFE6 example covers January 1990 through May 2012. Figures 89–90 give approximate daily return ranges in percent digitized over 100 equal intervals of chart width. Figures 91–92 give approximate squared-return autocorrelations rounded to 0.01. The source markers limit precision. These are visual summaries only. The ADF, KPSS and Tables 60–64 results are transcribed independently from the slides. No daily observations were reconstructed. Ljung–Box values of 0.00 reflect rounding. Double stars denote reported significance at 5% in GSP and GPH. Table 63 contains negative raw-return entries incompatible with a variance ratio. The CSV preserves these entries for review and the plot excludes them. The Lobato–Robinson plot uses two-sided 5% thresholds and negative scores favor positive memory under the chapter’s sign convention.

Run [SFEReturns_memory.py](SFEReturns_memory.py) with `python3 SFEReturns_memory.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[SFEReturns_ranges.csv](SFEReturns_ranges.csv) · [SFEReturns_squared_acf.csv](SFEReturns_squared_acf.csv) · [SFEReturns_diagnostics.csv](SFEReturns_diagnostics.csv)

[![Returns and squared returns](SFEReturns_indices.png)](SFEReturns_indices.pdf)

[![Stock return ranges](SFEReturns_stocks.png)](SFEReturns_stocks.pdf)

[![Squared index return correlations](SFEReturns_acf_indices.png)](SFEReturns_acf_indices.pdf)

[![Squared stock return correlations](SFEReturns_acf_stocks.png)](SFEReturns_acf_stocks.pdf)

[![Ljung–Box p-values](SFEReturns_LB.png)](SFEReturns_LB.pdf)

[![Local Whittle estimates](SFEReturns_GSP.png)](SFEReturns_GSP.pdf)

[![GPH estimates](SFEReturns_GPH.png)](SFEReturns_GPH.pdf)

[![Rescaled variance](SFEReturns_VS.png)](SFEReturns_VS.pdf)

[![Lobato–Robinson scores](SFEReturns_LR.png)](SFEReturns_LR.pdf)

[![Bandwidth comparison](SFEReturns_summary.png)](SFEReturns_summary.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
