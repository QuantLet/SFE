## SFEnnjpyusd in Python

Three lagged yen prices feed three Gaussian units. The output estimates the change from the last close. The first 80% of prices determine scaling, centres and coefficients. The lower panel shows one-step forecasts using observed lags. This removes the original R implementation’s dependence on the test range.

![SFEnnjpyusd](SFEnnjpyusd_PY.png)

With Python 3.13.9, run `python -m pip install -r requirements.txt` and `python SFEnnjpyusd.py` here. The script checks the transparent PNG against the Chapter 20 file. Other font or rendering libraries may produce different bytes. The reference build uses FreeType 2.13.3 on macOS.

## Earlier implementations

<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEnnjpyusd

Published in: Statistics of Financial Markets

Description: Shows the forecasting of the exchange rate time series JPY/USD using RBF (radial basis function) neural networks considering 3 periods of time dependency. 80% of data is taken as training set and 20% as validation set.

Keywords: approximation, data visualization, exchange-rate, financial, forecast, graphical representation, neural-network, plot, rbf, time-series, visualization

See also: SFEnnarch

Author: Awdesch Melzer

Submitted: Thu, July 16 2015 by quantomas

Datafiles: XFGTHBbasket1.dat

Example: Plots the real exchange rate JPY/USD (red) versus its approximation through RBF neural network (blue): training set(above) and forecasts(below).

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3387-SFEnnjpyusd/SFEnnjpyusd-1.png" alt="Image" />
</div>


