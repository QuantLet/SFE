## SFEdescgrad in Python

The target is the first binary input. The eight points start at (−0.7, 0.7). A step of 0.2 with the full derivative gives the same update as absorbing the sigmoid slope into the learning rate.

![SFEdescgrad](SFEdescgrad_PY.png)

With Python 3.13.9, run `python -m pip install -r requirements.txt` and `python SFEdescgrad.py` here. The script checks the transparent PNG against the Chapter 20 file. Other font or rendering libraries may produce different bytes. The reference build uses FreeType 2.13.3 on macOS.

## Earlier implementations

<div style="margin: 0; padding: 0; text-align: center; border: none;">
<a href="https://quantlet.com" target="_blank" style="text-decoration: none; border: none;">
<img src="https://github.com/StefanGam/test-repo/blob/main/quantlet_design.png?raw=true" alt="Header Image" width="100%" style="margin: 0; padding: 0; display: block; border: none;" />
</a>
</div>

```
Name of QuantLet: SFEdescgrad

Published in: Statistics of Financial Markets

Description: Minimizes the error function Q(w) using sigmoid function as activation function, following method of descending gradients.

Keywords: descending-gradients, graphical representation, learning-rule, neural-network, optimization, plot, sigmoid

See also: SFEerrorsurf, SFEerrorsurf

Author: Joanna Tomanek, Awdesch Melzer

Author[Matlab]: Ioana Balcau, Joanna Tomanek

Submitted: Thu, July 16 2015 by quantomas

Submitted[Matlab]: Tue, August 30 2016 by Xiu Xu

Example: Plot of gradients descent proceedings.

```
<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3382-SFEdescgrad/SFEdescgrad-1.png" alt="Image" />
</div>

<div align="center">
<img src="https://raw.githubusercontent.com/QuantLet/SFE/master/QID-3382-SFEdescgrad/SFEdescgrad-1_m.png" alt="Image" />
</div>


