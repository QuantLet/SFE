# SFErealizedTests

## SFE6 · Realized volatility and stationarity tests

Compare the reported ADF and KPSS statistics for daily realized kernel estimates from 2006–2009. The CSV transcribes the statistics and critical values in Figures 85 and 86 of the Long Memory lecture. The plots reproduce those comparisons from the reported values. No transaction data or re-estimated statistics are included.

The dashed lines show the reported 1% critical values. ADF rejects a unit root to the left and KPSS rejects trend stationarity to the right. The reported cutoffs correspond to different deterministic specifications. Joint rejection alone does not identify long memory. [Reported statistics](SFErealizedTests.csv)

Run [`SFErealizedTests.py`](SFErealizedTests.py) with `python3 SFErealizedTests.py` in this folder using NumPy and Matplotlib. Each transparent PNG links to its vector PDF.

[![Sample periods](SFErealizedTests_samples.png)](SFErealizedTests_samples.pdf)

[![Google and Johnson & Johnson](SFErealizedTests_GOOG_JNJ.png)](SFErealizedTests_GOOG_JNJ.pdf)

[![AIG and Goldman Sachs](SFErealizedTests_AIG_GS.png)](SFErealizedTests_AIG_GS.pdf)
