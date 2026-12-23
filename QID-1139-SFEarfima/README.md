<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## SFE6 · Long memory, slides 7–8

Compare exact autocorrelations and spectral densities of ARFIMA(0, d, 0) processes for d = 0.2 and 0.4 with unit innovation variance.

Run [SFEarfima_memory.py](SFEarfima_memory.py) with `python3 SFEarfima_memory.py` in this folder. NumPy and Matplotlib are required. Each transparent PNG below links to its vector PDF.

[![Autocorrelation decay](SFEarfima_acf.png)](SFEarfima_acf.pdf)

[![Spectral density](SFEarfima_spectrum.png)](SFEarfima_spectrum.pdf)


```
Name of QuantLet: SFEarfima

Published in: Statistics of Financial Markets

Description: Produces plots of the fractional integrated ARMA - ARFIMA(p,d,q) models.

Keywords: arfima, arma, autoregressive, moving-average,  linear, discrete, time-series, process, stochastic-process, stochastic, simulation, graphical representation, plot

Author: Piotr Majer, Marius Sterling

Submitted: Tue, July 05 2011 by Maria Osipenko

Example: Plots of ARFIMA(AR,MA,d) (top) and ARFIMA(AR,MA,-d) (bottom) models.

Code warning: 
- 1: 'In fracdiff.sim(N, AR, MA, d1) :'
- 2: 'ar-part of fracdiff model is not stationary!!'

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-1139-SFEarfima/SFEarfima-1.png" alt="Image" />
</div>

## SFE6 · Autocorrelations and shock responses

Compare the exact autocorrelations and unit shock responses of ARFIMA(0, 0.3, 0) on logarithmic axes. Check both large-lag approximations at lag 1000.

Run [SFEarfima_decay.py](SFEarfima_decay.py) with `python3 SFEarfima_decay.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Autocorrelations and shock responses](SFEarfima_decay.png)](SFEarfima_decay.pdf)

## SFE6 · Persistence after a level shift

A shift in the mean induces apparent persistence in independent noise. Compare the sample ACF before and after removing local means. The second figure contrasts the variance of changes over increasing horizons for a random walk and ARFIMA(0, 0.4, 0).

Run [SFEarfima_diagnostics.py](SFEarfima_diagnostics.py) with `python3 SFEarfima_diagnostics.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Persistence after a level shift](SFEarfima_shift.png)](SFEarfima_shift.pdf)

[![Variance of changes by horizon](SFEarfima_horizon.png)](SFEarfima_horizon.pdf)

## SFE6 · Time and frequency domains

Compare the autocorrelation and spectral density of ARFIMA(0, d, 0) for two values of d. Then estimate d from 256 simulated Gaussian observations with d = 0.35 and known zero mean. The exact likelihood uses a Cholesky factorization and profiles out the marginal variance. A direct Gaussian calculation checks the result. See Sowell (1992), https://doi.org/10.1016/0304-4076(92)90084-5.

Run [SFEarfima_ML.py](SFEarfima_ML.py) with `python3 SFEarfima_ML.py` in this directory. The script uses NumPy, SciPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Time and frequency domains](SFEarfima_domains.png)](SFEarfima_domains.pdf)

[![Exact Gaussian likelihood](SFEarfima_likelihood.png)](SFEarfima_likelihood.pdf)

## SFE6 · ARFIMA shock responses

Compare the impulse responses of AR(1) and ARFIMA(1, 0.3, 0) at horizons 5 to 100. Both use an AR coefficient of 0.6. Convolution of the AR coefficients with the fractional integration weights gives the response. A recurrence checks the calculation.

Run [SFEarfima_response.py](SFEarfima_response.py) with `python3 SFEarfima_response.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![ARFIMA shock responses](SFEarfima_response.png)](SFEarfima_response.pdf)
