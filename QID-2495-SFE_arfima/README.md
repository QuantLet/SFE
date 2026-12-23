<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

## SFE6 · Long memory, slides 9–10

Compute fractional differencing coefficients for d = 0.4 and impulse responses for d = 0.2 and 0.4. Check that the filters invert each other through lag 50.

Run [SFE_arfima_filters.py](SFE_arfima_filters.py) with `python3 SFE_arfima_filters.py` in this folder. NumPy and Matplotlib are required. Each transparent PNG below links to its vector PDF.

[![Fractional differences](SFE_arfima_difference.png)](SFE_arfima_difference.pdf)

[![Impulse responses](SFE_arfima_response.png)](SFE_arfima_response.pdf)


```
Name of QuantLet: SFE_arfima

Published in: Statistics of Financial Markets

Description: ‚Computes the arfima(p,d,q) time series and plots two examples with different n and d‘

Keywords: FARIMA, arfima, plot, time-series, polynomial

Author: Daniel T. Pele

Submitted: Wed, November 30, 2016 by Lusine Nazaretyan

Input: 
- d: fractionally differencing parameter (long memory)
- AR: coefficients of the AR polynomial
- N: Length of the generated time series
- MA: coefficients of the MA polynomial

Example: ‚Plot two examples with n1=1000, n2=1000, d1=0.4, d2=-04  p = q = 1, AR = {1}, MA = {1}‘

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-2495-SFE_arfima/SFE_arfima_m.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-2495-SFE_arfima/SFE_arfima_sas.png" alt="Image" />
</div>

## SFE6 · Shock persistence

Compare impulse responses for five orders of integration from −0.3 to 1. The random walk retains the entire shock, whereas the nonstationary process with d = 0.7 eventually loses it.

Run [SFE_arfima_regimes.py](SFE_arfima_regimes.py) with `python3 SFE_arfima_regimes.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Shock persistence](SFE_arfima_regimes.png)](SFE_arfima_regimes.pdf)

## SFE6 · ARFIMA impulse responses

At fixed d = 0.3, the AR coefficient affects the amplitude of the response while its tail exponent remains −0.7. The paired ARFIMA(1,d,1) paths use the same Gaussian shocks, a 5,000-step burn-in and 1,000 retained observations. Setting the AR and MA coefficients to 0.5 and 0.2 avoids unit roots and makes the effects of d = ±0.4 comparable.

Run [SFE_arfima_examples.py](SFE_arfima_examples.py) with `python3 SFE_arfima_examples.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![ARFIMA impulse responses](SFE_arfima_scales.png)](SFE_arfima_scales.pdf)

[![Matched ARFIMA paths](SFE_arfima_paths.png)](SFE_arfima_paths.pdf)
