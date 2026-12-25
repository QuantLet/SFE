## SFEnnarch in Python

The three Gaussian units use three lagged GBP/USD log returns, the lagged German yield and the lagged gold return from SFM02.dat. The model fits the conditional mean by least squares and log variance by Gaussian quasi-likelihood. The lower panel shows the square root of the fitted variance in percentage points. This in-sample illustration follows the documented predictors and corrects the variance scale in the R chart.

![SFEnnarch](SFEnnarch_PY.png)

With Python 3.13.9, run `python -m pip install -r requirements.txt` and `python SFEnnarch.py` here. The script checks the transparent PNG against the Chapter 20 file. Other font or rendering libraries may produce different bytes. The reference build uses FreeType 2.13.3 on macOS.

## Earlier implementations

<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEnnarch

Published in: Statistics of Financial Markets

Description: Shows the conditional volatilities estimated from the log returns of the exchange rate time series BP/USD together with some financial indicators using RBF (radial basis function) neural networks considering 3 periods of time dependency.

Keywords: data visualization, exchange-rate, financial, graphical representation, log-returns, neural-network, plot, rbf, time-series, visualization, volatility

See also: SFEnnjpyusd, SFEnnjpyusd

Author: Awdesch Melzer

Submitted: Thu, July 16 2015 by quantomas

Datafiles: SFM02.dat

Example: Plots log returns of exchange rate BP/USD and conditional volatility estimated using RBF neural networks for an AR(3)-ARCH(3) process with yields on 10 yrs. german bonds and log returns on Krugerrand gold as financial indicators.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3386-SFEnnarch/SFEnnarch-1.png" alt="Image" />
</div>


