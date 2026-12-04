<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFSbottomstraddle

Published in: Statistics of Financial Markets

Description: Combines a long call and a long put at the same strike. Calculates the cost, expiry payoff and financed profit per share.

Keywords: straddle, option premium, payoff, Python

Author: Daniel Traian Pele

Date: 2026-11-30

Datafile: observations.csv

Input: AMZN.US, SVENY01. EODHD unadjusted Amazon closes and the Federal Reserve one-year zero yield. Option premiums are Black-Scholes values with zero dividends, a 60-return historical volatility estimate, and actual/365 time to expiry.

Data source: 
- https://eodhd.com/financial-apis/api-for-historical-data-and-volumes
- https://www.federalreserve.gov/data/nominal-yield-curve.htm

Original SFS implementation: Lasse Groth (2015)

Related QuantLet: https://github.com/QuantLet/SFS/tree/cdfe4f164dbeaa776e8cef237b9d3e5433d0cb5c/QID-3525-SFSbottomstraddle

Code: SFSbottomstraddle.py

Output: 
- SFSbottomstraddle.csv
- SFSbottomstraddle_legs.csv
- SFSbottomstraddle_summary.csv
- SFSbottomstraddle.png
- SFSbottomstraddle.pdf

Example: Install requirements.txt and run python SFSbottomstraddle.py from this folder. The script uses the included observations and regenerates the listed outputs.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/SFSbottomstraddle/SFSbottomstraddle.png" alt="Image" />
</div>

