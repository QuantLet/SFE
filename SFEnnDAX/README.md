# Neural networks for absolute DAX returns

Run python -m pip install -r requirements.txt and then python SFEnnDAX.py. Python recreates the OR and XOR plot, both DAX figures and the daily forecast table. The other figures in the presentation come from the original Chapter 20 slides.

The close series is the frozen Yahoo Finance ^GDAXI sample from [SFE_BoxJenAbs](https://github.com/QuantLet/SFM2-SS16-ToDo/tree/master/SFE_BoxJenAbs), 2 January 2018 to 21 December 2026. Data columns are date and close without a header.

The four-unit network predicts absolute daily log returns in percent from one-, five- and 22-day trailing averages. The last 249 returns are held out. Input scaling and weights use training data alone. All models use actual past observations at each forecast origin. The 22-day feature requires 22 observations before the first target. The network has 2,007 training pairs. The ARMA model and training mean use all 2,029 training returns.

The network has a linear output. Its forecasts are positive in this sample but the model does not impose positivity. This is one fixed seed and one test period. A sensitivity exercise could repeat training with different seeds and an earlier validation period. Reported loss comparisons use two-sided asymptotic normal tests with five Newey–West lags.

## Reproducing the slides

The reference environment uses Python 3.13.9 and FreeType 2.13.3. Run these commands inside this folder. Differences in font rendering or numerical libraries can change file hashes.

```sh
python -m pip install -r requirements.txt
python SFEnnDAX.py
shasum -a 256 -c SHA256SUMS
```

### Slide 19 · OR and XOR boundaries

![OR and XOR boundaries](xor.png)

### Slide 68 · Absolute returns and forecasts

![Absolute returns and forecasts](forecast.png)

### Slide 72 · Cumulative squared loss relative to the mean

![Cumulative squared loss relative to the mean](loss.png)
