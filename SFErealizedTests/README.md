# SFErealizedTests

## SFE6 · Realized volatility and stationarity tests

Compare the reported ADF and KPSS statistics for daily realized kernel estimates from 2006–2009. The CSV transcribes the statistics and critical values in Figures 85 and 86 of the Long Memory lecture. The plots reproduce those comparisons from the reported values. No transaction data or re-estimated statistics are included.

The dashed lines show the reported 1% critical values. ADF rejects a unit root to the left and KPSS rejects trend stationarity to the right. The reported cutoffs correspond to different deterministic specifications. Joint rejection alone does not identify long memory. [Reported statistics](SFErealizedTests.csv)

Run [`SFErealizedTests.py`](SFErealizedTests.py) with `python3 SFErealizedTests.py` in this folder using NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Sample periods](SFErealizedTests_samples.png)](SFErealizedTests_samples.pdf)

[![Google and Johnson & Johnson](SFErealizedTests_GOOG_JNJ.png)](SFErealizedTests_GOOG_JNJ.pdf)

[![AIG and Goldman Sachs](SFErealizedTests_AIG_GS.png)](SFErealizedTests_AIG_GS.pdf)

## SFE6 · Persistence in daily realized volatility

Reproduce the realized volatility correlograms and bandwidth comparisons from Figures 87–88 and Tables 56–58 of the Long Memory lecture. Run [SFErealizedTests_memory.py](SFErealizedTests_memory.py) with `python3 SFErealizedTests_memory.py` in this directory using NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

The [ACF coefficients](SFErealizedTests_acf.csv) are approximate. We digitized the marker centers at lags 0 to 80 using the zero and unit levels on the original axes. Three decimals preserve the plot resolution. The script calculates approximate cumulative Ljung–Box statistics from these coefficients for 1,003 observations. It rounds the results to hundreds for display. This resolves inconsistencies in Figure 88, where the reported Q decreases with lag. The red dashed lines show pointwise 95% white noise bounds.

The [estimates and test statistics](SFErealizedTests_memory.csv) reproduce the published slide values, without fitting models to transaction data. Tables 56 and 57 report rejection of zero memory at 1% for all estimates. The GPH cutoff is 0.01. The red line marks the covariance stationarity boundary of 0.5 for fractional integration. In Table 58 red marks failure to reject short memory at 5% using 0.1869 as the critical value.

[![Realized volatility ACF for Google and Johnson & Johnson](SFErealizedTests_acf_GOOG_JNJ.png)](SFErealizedTests_acf_GOOG_JNJ.pdf)

[![Realized volatility ACF for AIG and Goldman Sachs](SFErealizedTests_acf_AIG_GS.png)](SFErealizedTests_acf_AIG_GS.pdf)

[![Local Whittle estimates](SFErealizedTests_GSP.png)](SFErealizedTests_GSP.pdf)

[![GPH estimates](SFErealizedTests_GPH.png)](SFErealizedTests_GPH.pdf)

[![Rescaled variance tests](SFErealizedTests_VS.png)](SFErealizedTests_VS.pdf)

## SFE6 · Realized volatility and the Lobato–Robinson test

Table 59 reports Lobato–Robinson scores for realized volatility. All four fall below the lower critical value of −1.96 for a two-sided 5% test. Under the chapter’s sign convention, negative scores favor positive memory.

Run [SFErealizedTests_LR.py](SFErealizedTests_LR.py) with `python3 SFErealizedTests_LR.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[SFErealizedTests_LR.csv](SFErealizedTests_LR.csv)

[![Realized volatility and the Lobato–Robinson test](SFErealizedTests_LR.png)](SFErealizedTests_LR.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
