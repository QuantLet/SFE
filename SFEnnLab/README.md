# SFEnnLab • Neural Networks, Chapter 20

Run python -m pip install -r requirements.txt followed by python SFEnnLab.py. The script produces test.csv and the three transparent PNG files in the chapter. Use shasum -a 256 -c SHA256SUMS to compare outputs under the same runtime and fonts.

The DAX and Russell 2000 snapshots contain dates and index levels from archived Yahoo Finance series. DAX data match the previous Chapter 20 example and [SFE_BoxJenAbs](https://github.com/QuantLet/SFM2-SS16-ToDo/tree/master/SFE_BoxJenAbs). Russell 2000 data come from the [frozen Chapter 14 series](https://github.com/achl0902-web/back-testing/blob/128d3f3fb9c08be57899967ac1489e1ecfaa5835/qld/data/macro/Y_RUT.csv).

The networks use four tanh units and 1,500 full-batch gradient steps. Training uses 2,007 complete rows through December 2025. All scores cover 249 DAX sessions from 2 January to 21 December 2026. Yesterday’s signed return and mean absolute returns over 1, 5 and 22 sessions are standardised on the training sample. Each regression predicts the close-to-close log return in percent. Direction counts use its sign. The forecast origin is just before Frankfurt opens. An overnight move has already occurred. This exercise measures forecast accuracy, not the profit from a trade at the open.

The same-date US feature deliberately includes unavailable information on joint trading days. On US holidays both rules carry forward the last available US return. The cumulative gap is the model’s squared error less the squared error of predicting zero, summed across dates.

The crash alarm uses only DAX data and a fixed training percentile. At a unit cost per false alarm and cost c per miss, expected classroom loss is evaluated by the observed counts. No actual hedging costs are inferred. The butterfly is an algebraic example with a hypothetical premium. It uses no observed option quotes.

## Reproducing the slides

The reference environment uses Python 3.13.9 and FreeType 2.13.3. Run these commands inside this folder. Differences in font rendering or numerical libraries can change file hashes.

```sh
python -m pip install -r requirements.txt
python SFEnnLab.py
shasum -a 256 -c SHA256SUMS
```

### Slide 78 · US close timing and cumulative forecast loss

![US close timing and cumulative forecast loss](clock.png)

### Slide 81 · DAX loss probabilities and observed tail events

![DAX loss probabilities and observed tail events](alarm.png)

### Slide 88 · Butterfly payoff and profit

![Butterfly payoff and profit](butterfly.png)
