"""Reproduce the four-market application in SFE6, Chapter 14, slides 47–73."""

from pathlib import Path
from urllib.request import urlopen
import csv
import warnings
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2
from scipy.signal import lfilter
from statsmodels.tsa.stattools import adfuller, kpss, acf
from statsmodels.tools.sm_exceptions import InterpolationWarning
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent
REV = "128d3f3fb9c08be57899967ac1489e1ecfaa5835"
URL = (
    "https://raw.githubusercontent.com/achl0902-web/back-testing/"
    + REV
    + "/qld/data/macro/Y_{}.csv"
)
names = ["DAX", "FTSE 100", "Nikkei 225", "Russell 2000"]
symbols = ["GDAXI", "FTSE", "N225", "RUT"]
B, R = "#0B4574", "#D9374C"
plt.rcParams.update(
    {
        "font.family": (
            "Helvetica Neue"
            if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
            else "DejaVu Sans"
        ),
        "font.size": 17,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)


def series(symbol):
    path = ROOT / (symbol + ".csv")
    lines = (
        path.read_text()
        if path.exists()
        else urlopen(URL.format(symbol), timeout=60).read().decode()
    ).splitlines()
    a = np.loadtxt(
        [s for s in lines if "2005-01-01" <= s[:10] <= "2026-12-21"],
        dtype=str,
        delimiter=",",
    )
    t = a[:, 0].astype("datetime64[D]")
    p = a[:, 1].astype(float)
    assert (
        (np.diff(t).astype(int) > 0).all()
        and (p > 0).all()
        and t[-1] == np.datetime64("2026-12-21")
    )
    return t[1:], 100 * np.diff(np.log(p))


def vs(x, q):
    z = x - x.mean()
    s = z.cumsum()
    n = len(z)
    omega = (
        z @ z + 2 * sum((1 - h / (q + 1)) * (z[h:] @ z[:-h]) for h in range(1, q + 1))
    ) / n
    assert omega > 0
    return s.var() / (n * omega)


def memory(x, m):
    freq = np.arange(1, m + 1) * 2 * np.pi / len(x)
    I = abs(np.fft.rfft(x - x.mean())[1 : m + 1]) ** 2
    log = np.log(freq)
    z = log - log.mean()
    lr = np.sqrt(m) * np.dot(I, z) / I.sum()
    gph = -np.polyfit(np.log(4 * np.sin(freq / 2) ** 2), np.log(I), 1)[0]
    lw = minimize_scalar(
        lambda d: np.log(np.mean(I * np.exp(2 * d * z))),
        bounds=(-0.99, 1.49),
        method="bounded",
    ).x
    return lw, gph, lr


def forecasts(t, x):
    """Fixed filters. Normalize scale on pre-2020 data. Each forecast uses 250 past sessions."""
    k = np.arange(1, 251)
    d = 0.4
    frac = np.r_[d, d * np.cumprod((k[:-1] - d) / k[1:])]
    mix = 0.5 * frac + 0.5 * 0.05 * 0.8 ** (k - 1)
    train = (t < np.datetime64("2020-01-01")) & (np.arange(len(t)) >= 250)
    test = t >= np.datetime64("2020-01-01")
    var = x[train].var()
    out = []
    for w, news in [(frac, (abs(x) - x / 3) ** 2), (mix, x**2)]:
        f = lfilter(np.r_[0, w], [1.0], news)
        out.append(var * (0.1 + 0.9 * f[test] / f[train].mean()))
    f = np.array(out)
    return t[test], np.sqrt(f), np.mean(np.log(f) + x[test] ** 2 / f, axis=1)


dates, X = map(list, zip(*(series(s) for s in symbols)))
A = [abs(x) for x in X]
S = [x * x for x in X]
V = [np.sqrt(s[-(len(s) // 5 * 5) :].reshape(-1, 5).sum(1)) for s in S]
vt = [t[::-5][::-1][-len(v) :] for t, v in zip(dates, V)]
F = [forecasts(t, x) for t, x in zip(dates, X)]


def stats(x):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", InterpolationWarning)
        ad = adfuller(x, regression="c", autolag="BIC")
        kp = kpss(x, regression="c", nlags="auto")
    r = acf(x, nlags=100, fft=True)[1:]
    n = len(x)
    lb = n * (n + 2) * np.cumsum(r**2 / (n - np.arange(1, 101)))
    return dict(
        n=n,
        sd=x.std(ddof=1),
        q95=np.quantile(abs(x), 0.95),
        maximum=max(abs(x)),
        ADF=ad[0],
        KPSS=kp[0],
        ADF_lags=ad[2],
        KPSS_lags=kp[2],
        acf1=r[0],
        acf20=r[19],
        acf80=r[79],
        **{"LB" + str(q): chi2.sf(lb[q - 1], q) for q in (5, 10, 20, 40, 100)},
        **{"VS" + str(q): vs(x, q) for q in (5, 10, 25, 50, 100)},
        **{
            method + str(i): value
            for i, power in enumerate([0.5, 0.6, 0.7])
            for method, value in zip(["LW", "GPH", "LR"], memory(x, int(n**power)))
        },
    )


def calculate():
    for i, x in enumerate(X):
        print(
            names[i],
            dates[i][0],
            dates[i][np.argmax(abs(x))],
            vt[i][np.argmax(V[i])],
            F[i][2],
            np.corrcoef(F[i][1])[0, 1],
        )
    with (ROOT / "estimates.csv").open("w") as f:
        w = csv.writer(f)
        for label, group in zip(
            ["return", "absolute", "squared", "volatility"], [X, A, S, V]
        ):
            for name, x in zip(names, group):
                row = stats(x)
                if name == names[0] and label == "return":
                    w.writerow(["measure", "market", *row])
                w.writerow([label, name, *row.values()])


if __name__ == "__main__":
    calculate()


def plot(f, i):
    with (ROOT / "estimates.csv").open() as src:
        rows = list(csv.DictReader(src))

    def get(g, key):
        return np.array([float(r[key]) for r in rows[4 * g : 4 * g + 4]])

    def table(labels, cols, fmt=None, red=None):
        a = f.add_axes([0.012, 0.025, 0.976, 0.95])
        a.axis("off")
        a.set(xlim=(0, 1), ylim=(-0.55, 4.6))
        for j, name in enumerate(names):
            a.text(0.012, 3 - j, name, va="center", color=B, fontsize=19)
        a.axhline(3.63, color=B, lw=1)
        for k, (label, col) in enumerate(zip(labels, cols)):
            x = 0.205 + 0.78 * (k + 0.5) / len(cols)
            a.text(x, 4.13, label, va="center", ha="center", color=B, fontsize=18)
            for j, v in enumerate(col):
                txt = fmt(v, k) if fmt else f"{v:.3f}"
                a.text(
                    x,
                    3 - j,
                    txt,
                    ha="center",
                    va="center",
                    fontsize=19,
                    color=R if red and red(v, k, j) else "black",
                )

    def axes(j):
        a = f.add_axes([0.065 + j * 0.50, 0.21, 0.408, 0.665])
        a.tick_params(labelsize=15)
        return a

    def time(a, t, x, limit, color=B):
        a.plot(t, x, color=color, lw=1.05)
        a.set(
            ylim=limit, xlim=(np.datetime64("2005-01-01"), np.datetime64("2027-01-01"))
        )
        yr = ["2006", "2012", "2018", "2024"]
        a.set_xticks(np.array(yr, dtype="datetime64[Y]"), yr)

    def matrix(g, keys):
        return [get(g, k) for k in keys]

    def dots(cols, labels, limits=None, critical=()):
        a = f.add_axes([0.19, 0.175, 0.77, 0.67])
        a.set_yticks(range(4), names)
        a.set_ylim(3.45, -0.5)
        for k, (col, label) in enumerate(zip(cols, labels)):
            a.scatter(
                col,
                np.arange(4) + 0.20 * (k - (len(cols) - 1) / 2),
                s=98,
                c=[B, R, "black"][k],
                label=label,
                zorder=3,
                marker=["o", "s", "^"][k],
            )
        for x in critical:
            a.axvline(x, color="black", ls="--", lw=1)
        if limits:
            a.set_xlim(limits)
        a.legend(
            ncol=len(cols),
            loc="lower center",
            bbox_to_anchor=(0.5, 0.98),
            frameon=False,
            fontsize=16,
        )

    qs = [5, 10, 25, 50, 100]
    powers = ["0.5", "0.6", "0.7"]
    if i == 47:
        table(
            ["Returns", "SD (%)", "95th pct. (%)", "Max. abs. (%)"],
            matrix(0, ["n", "sd", "q95", "maximum"]),
            lambda v, k: f"{v:,.0f}" if k == 0 else f"{v:.2f}",
            lambda v, k, j: k == 2 and j == 3,
        )
    elif i == 48:
        table(
            ["Largest move", "Log return (%)", "Days over 5%"],
            [
                [str(t[np.argmax(abs(x))]) for t, x in zip(dates, X)],
                [x[np.argmax(abs(x))] for x in X],
                [sum(abs(x) > 5) for x in X],
            ],
            lambda v, k: f"{v:+.2f}" if k == 1 else str(v),
            lambda v, k, j: k == 1 and v > 0,
        )
    elif i == 49:
        dots(
            [get(g, "acf1") for g in [0, 1, 2]],
            ["Returns", "Absolute returns", "Squared returns"],
            (-0.14, 0.39),
            [0],
        )
    elif i in [50, 62, 71]:
        table(
            [f"$q={q}$" for q in qs],
            matrix({50: 1, 62: 3, 71: 2}[i], ["VS" + str(q) for q in qs]),
            lambda v, k: f"{v:.4f}",
            lambda v, k, j: v > 0.1869,
        )
    elif i in [51, 60, 61, 69, 70]:
        g = 1 if i == 51 else 3 if i <= 61 else 2
        method = "GPH" if i in (61, 70) else "LW"
        cols = matrix(g, [method + str(k) for k in range(3)])
        table(
            [r"$\alpha=" + p + "$" for p in powers] + ["Range"],
            cols + [np.ptp(cols, axis=0)],
            red=lambda v, k, j: k < 3 and v >= 0.5,
        )
    elif i == 52:
        table(
            [r"$m$", r"$\widehat{d}$", "Std. error", "Lower 95%", "Upper 95%"],
            [
                np.floor(get(1, "n") ** 0.6),
                get(1, "LW1"),
                0.5 / np.sqrt(np.floor(get(1, "n") ** 0.6)),
                get(1, "LW1") - 0.98 / np.sqrt(np.floor(get(1, "n") ** 0.6)),
                get(1, "LW1") + 0.98 / np.sqrt(np.floor(get(1, "n") ** 0.6)),
            ],
            lambda v, k: f"{v:.3f}" if k else f"{v:.0f}",
        )
    elif i == 53:
        for j in range(2):
            a = axes(j)
            t, h, _ = F[j]
            for y, c in zip(h, [B, R]):
                a.plot(t[:127], y[:127], lw=2.6, c=c)
            a.set_title(names[j], color=B)
            a.set_ylim(0, 12)
            a.set_xticks(
                np.array(
                    ["2020-01-15", "2020-03-15", "2020-05-15"], dtype="datetime64[D]"
                ),
                ["Jan", "Mar", "May"],
            )
    elif i == 54:
        cols = np.array([v[2] for v in F]).T
        table(
            ["Asymmetric", "Mixture", "Difference", "Correlation"],
            [*cols, cols[0] - cols[1], [np.corrcoef(h)[0, 1] for t, h, s in F]],
            red=lambda v, k, j: k < 2 and v == min(cols[:, j]),
        )
    elif i == 55:
        table(
            ["Days", "Blocks", "Median (%)", "Peak (%)", "Peak block end"],
            [
                get(0, "n"),
                get(3, "n"),
                [np.median(v) for v in V],
                get(3, "maximum"),
                [str(t[np.argmax(v)]) for t, v in zip(vt, V)],
            ],
            lambda v, k: f"{v:,.0f}" if k < 2 else str(v) if k == 4 else f"{v:.2f}",
        )
    elif i in [56, 57, 64, 65]:
        rv = i < 60
        for j in range(2):
            k = j + 2 * (i % 2)
            a = axes(j)
            time(
                a,
                vt[k] if rv else dates[k],
                V[k] if rv else X[k],
                (0, 22) if rv else (-17, 17),
            )
            a.set_title(names[k], color=B)
            a.text(
                0.5,
                -0.235,
                "ADF  %.2f       KPSS  %.3f"
                % (get(3 if rv else 0, "ADF")[k], get(3 if rv else 0, "KPSS")[k]),
                ha="center",
                va="center",
                transform=a.transAxes,
                fontsize=16,
            )
    elif i in [58, 59, 66, 67]:
        for j in range(2):
            k = j + 2 * (i % 2)
            a = axes(j)
            x = (V if i < 60 else S)[k]
            y = acf(x, nlags=80, fft=True)[1:]
            a.vlines(np.arange(1, 81), 0, y, color=B, lw=2.3)
            a.axhline(0, color="black", lw=0.8)
            for s in (-1, 1):
                a.axhline(s * 1.96 / np.sqrt(len(x)), color=R, ls="--", lw=1.2)
            a.set(
                ylim=(-0.105, 0.73 if i < 60 else 0.47),
                xlim=(0, 81),
                xlabel="Lag (blocks)" if i < 60 else "Lag (sessions)",
            )
            a.set_title(names[k], color=B)
    elif i == 63:
        dots(
            matrix(3, ["LR0", "LR1", "LR2"]),
            [r"$\alpha=" + p + "$" for p in powers],
            critical=[-1.96],
        )
    elif i == 68:
        table(
            [
                r"$r$, 5",
                r"$r$, 20",
                r"$r$, 100",
                r"$r^2$, 5",
                r"$r^2$, 20",
                r"$r^2$, 100",
            ],
            [get(g, "LB" + str(q)) for g in (0, 2) for q in [5, 20, 100]],
            lambda v, k: "<0.001" if v < 0.001 else f"{v:.3f}",
            lambda v, k, j: v >= 0.05,
        )
    elif i == 72:
        dots(
            [get(0, "LR1"), get(2, "LR1")],
            ["Returns", "Squared returns"],
            (-16, 3),
            [-1.96, 1.96],
        )
    elif i == 73:
        dots(
            [get(g, "LW1") for g in (0, 2, 3)],
            ["Returns", "Squared returns", "Five-session volatility"],
            (-0.16, 0.54),
            [0],
        )
    else:
        raise ValueError(i)


if __name__ == "__main__":
    for i in range(47, 74):
        f = plt.figure(figsize=(12.5, 4.167))
        plot(f, i)
        for ext in ["png", "pdf"]:
            f.savefig(ROOT / f"SFE{i}.{ext}", dpi=150, transparent=True)
        plt.close(f)
