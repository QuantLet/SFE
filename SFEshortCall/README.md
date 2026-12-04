<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEshortCall

Published in: Statistics of Financial Markets

Description: Prices one written European call and plots the writer’s payoff and financed profit separately at expiry.

Keywords: European call, option writer, payoff, Python

Author: Daniel Traian Pele

Date: 2026-11-30

Datafile: observations.csv

Input: AMZN.US, SVENY01. EODHD unadjusted Amazon closes and the Federal Reserve one-year zero yield. Option premiums are Black-Scholes values with zero dividends, a 60-return historical volatility estimate, and actual/365 time to expiry.

Data source: 
- https://eodhd.com/financial-apis/api-for-historical-data-and-volumes
- https://www.federalreserve.gov/data/nominal-yield-curve.htm

Code: SFEshortCall.py

Output: 
- SFEshortCall.csv
- SFEshortCall_legs.csv
- SFEshortCall_summary.csv
- SFEshortCallPayoff.png
- SFEshortCallPayoff.pdf
- SFEshortCallProfit.png
- SFEshortCallProfit.pdf

Example: Install requirements.txt and run python SFEshortCall.py from this folder. The script uses the included observations and regenerates the listed outputs.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/SFEshortCall/SFEshortCallPayoff.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/SFEshortCall/SFEshortCallProfit.png" alt="Image" />
</div>

