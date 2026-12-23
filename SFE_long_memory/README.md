# Long memory across four equity indices

Chapter 14 of Statistics of Financial Markets, sixth edition. Slides 47–73.

Run `python3 SFE_long_memory.py` with NumPy, SciPy, statsmodels and Matplotlib. The script retrieves [four frozen daily index series](https://github.com/achl0902-web/back-testing/tree/128d3f3fb9c08be57899967ac1489e1ecfaa5835/qld/data/macro), writes [estimates.csv](estimates.csv) and renders the 27 figures as transparent PNGs and vector PDFs. For offline use, save Y_GDAXI.csv, Y_FTSE.csv, Y_N225.csv and Y_RUT.csv next to the script without the Y_ prefix. Remove local copies to restore the pinned data source.

## Sample

Daily index levels from the first session of January 2005 through 21 December 2026. Returns are 100 times the natural log price ratio on consecutive local sessions. There are 5,579 DAX, 5,549 FTSE 100, 5,372 Nikkei 225 and 5,526 Russell 2000 returns. No interpolation or alignment of exchange holidays. Index dividend conventions differ. Use this comparison for dependence, not relative investment performance.

## Methods

- Volatility is the square root of the sum of five squared daily percentage log returns. Disjoint blocks end on the final session. Incomplete leading blocks are dropped. This is a coarse daily-sampling measure, distinct from an intraday kernel.
- The ADF and KPSS tests include a constant. ADF selects lags by BIC. KPSS uses automatic lag selection. Ljung–Box columns give p-values for the indicated maximum lag.
- V/S uses centered partial sums, a population variance divisor and Bartlett long-run variance with q lags. The 5% critical value is 0.1869. Every variance ratio is nonnegative.
- LW, GPH and LR denote local Whittle, log-periodogram regression and the Lobato–Robinson statistic. Suffixes 0, 1, 2 use the integer part of sample size raised to 0.5, 0.6, 0.7 respectively. LR uses centered log frequency with the sign on slide 28. Negative scores favour positive memory. Confidence intervals are asymptotic and rely on model assumptions. Values at or above 0.5 require caution under stationarity.
- Slides 53–54 compare illustrative fixed filters, not maximum likelihood fits. The asymmetric filter uses fractional weights with d = 0.4 on squared asymmetric news. The mixture uses equal shares of these fractional weights and geometric weights 0.05 times 0.8 raised to lag minus one on squared returns. Both use 250 lags. Their variance forecasts are 10% of training variance plus 90% of a filtered series scaled to the training variance. Calibration ends in 2019. Scores from 2020 through the final session use log forecast variance plus squared return divided by forecast variance. Differences use unrounded losses. Correlations use forecast standard deviations.

## Figures

### 47. Daily moves

![Daily moves](SFE47.png)

### 48. Extreme moves

![Extreme moves](SFE48.png)

### 49. Lag one

![Lag one](SFE49.png)

### 50. V/S for absolute returns

![V/S for absolute returns](SFE50.png)

### 51. Local Whittle for absolute returns

![Local Whittle for absolute returns](SFE51.png)

### 52. Confidence intervals

![Confidence intervals](SFE52.png)

### 53. Volatility filters

![Volatility filters](SFE53.png)

### 54. Out-of-sample losses

![Out-of-sample losses](SFE54.png)

### 55. Five-session blocks

![Five-session blocks](SFE55.png)

### 56. European volatility

![European volatility](SFE56.png)

### 57. Japanese and US volatility

![Japanese and US volatility](SFE57.png)

### 58. European volatility ACF

![European volatility ACF](SFE58.png)

### 59. Japanese and US volatility ACF

![Japanese and US volatility ACF](SFE59.png)

### 60. Local Whittle for volatility

![Local Whittle for volatility](SFE60.png)

### 61. GPH for volatility

![GPH for volatility](SFE61.png)

### 62. V/S for volatility

![V/S for volatility](SFE62.png)

### 63. LR for volatility

![LR for volatility](SFE63.png)

### 64. European returns

![European returns](SFE64.png)

### 65. Japanese and US returns

![Japanese and US returns](SFE65.png)

### 66. European squared returns ACF

![European squared returns ACF](SFE66.png)

### 67. Japanese and US squared returns ACF

![Japanese and US squared returns ACF](SFE67.png)

### 68. Ljung–Box tests

![Ljung–Box tests](SFE68.png)

### 69. Local Whittle for squared returns

![Local Whittle for squared returns](SFE69.png)

### 70. GPH for squared returns

![GPH for squared returns](SFE70.png)

### 71. V/S for squared returns

![V/S for squared returns](SFE71.png)

### 72. LR comparison

![LR comparison](SFE72.png)

### 73. Memory across transformations

![Memory across transformations](SFE73.png)
