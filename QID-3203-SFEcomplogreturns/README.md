<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEcomplogreturns

Published in: Statistics of Financial Markets

Description: Plots daily log returns of FTSE 100 and DAX stocks (Bayer, Siemens and Volkswagen), for the period 3 January 2000 - 30 October 2006.

Keywords: 
- asset
- data visualization
- dax
- descriptive-statistics
- financial
- ftse100
- graphical representation
- index
- log-returns
- plot
- returns
- stock-price
- time-series

See also: 
- SFEfdescStat
- SFEfdescStat

Author: Awdesch Melzer

Author[Matlab]: Awdesch Melzer

Submitted: Wed, June 10 2015 by Lukas Borke

Submitted[Matlab]: Tue, August 30 2016 by Xiu Xu

Datafiles: 
- BAYERlevel(03.01.00-30.10.06).txt
- FTSElevel(03.01.00-30.10.06).txt
- SIEMENSlevel(03.01.00-30.10.06).txt
- VWlevel(03.01.00-30.10.06).txt

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3203-SFEcomplogreturns/SFEcomplogreturns-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3203-SFEcomplogreturns/SFEcomplogreturns-1_m.png" alt="Image" />
</div>

## SFE6 · Absolute daily log returns in 2004–2014

Compare the 95th percentile of absolute daily log returns in percent across the FTSE 100, Bayer, Siemens and Volkswagen. This edition uses 2,609 common observations from 7 May 2004 through 7 May 2014, giving 2,608 returns per series. The script reads the [SFEclose data](https://github.com/QuantLet/SFE/blob/bb766616df6f794a197532813199bae79a61fa0c/QID-2196-SFEclose/2004-2014_dax_ftse.csv) or accepts a local CSV path. It retains all rows in the source calendar. The original 2000–2006 example remains available above.

Run [SFEcomplogreturns_SFE6.py](SFEcomplogreturns_SFE6.py) with `python3 SFEcomplogreturns_SFE6.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Absolute daily log returns in 2004–2014](SFEcomplogreturns_SFE6.png)](SFEcomplogreturns_SFE6.pdf)

## SFE6 · Daily log returns

Plot daily percentage log returns on common axes for the FTSE 100, Bayer, Siemens and Volkswagen. The common SFEclose sample provides 2,608 daily returns per series from closing prices spanning 7 May 2004 through 7 May 2014. The script reads the pinned SFEclose CSV or accepts its local path as the first argument.

Run [SFEcomplogreturns_paths.py](SFEcomplogreturns_paths.py) with `python3 SFEcomplogreturns_paths.py` in this directory. The script uses NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Daily log returns](SFEcomplogreturns_paths.png)](SFEcomplogreturns_paths.pdf)

## SFE6 · Revised market application, 23 December 2026

[Four-market code, results and graphics](../SFE_long_memory) for Chapter 14, slides 47–73, supersede the historical application for these slides. The earlier files above remain available for replication.
