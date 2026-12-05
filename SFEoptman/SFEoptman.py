"""Insured and uninsured Amazon portfolio at expiry, floor USD 95 000 on USD 100 000.

Author: Daniel Traian Pele
"""
import datetime as dt
import math
import statistics
from math import exp, log, sqrt
from statistics import NormalDist
import numpy as np
from pathlib import Path
import csv

OUTPUT = Path(__file__).resolve().parent

def history(series):
    with (OUTPUT / "observations.csv").open() as data:
        return {row["date"]: float(row["value"]) for row in csv.DictReader(data)
                if row["series"] == series}

def write_csv(name, header, values):
    with (OUTPUT / (name + ".csv")).open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(header)
        writer.writerows(values)

START, END = "2026-08-27", "2026-11-25"
DAYS = (dt.date.fromisoformat(END) - dt.date.fromisoformat(START)).days
T = DAYS / 365
AMZN = history("AMZN.US")
S0, ST = AMZN[START], AMZN[END]
RATE = history("SVENY01")[START] / 100
pretrade = [AMZN[day] for day in sorted(AMZN) if day <= START][-61:]
if len(pretrade) != 61:
    raise ValueError("A full window of 60 daily log returns is required.")
SIGMA = statistics.stdev(math.log(b / a) for a, b in zip(pretrade, pretrade[1:])) * math.sqrt(252)
CAPITAL, FLOOR = 100_000., 95_000.

def axes(xlabel, ylabel):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(5.5, 2.95), layout="constrained")
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    return fig, ax

def save(fig, name):
    import matplotlib.pyplot as plt
    fig.savefig(OUTPUT / (name + ".pdf"), transparent=True, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUTPUT / (name + ".png"), dpi=180, transparent=True)
    plt.close(fig)

def put_premium(strike):
    normal = NormalDist()
    total_vol = SIGMA * sqrt(T)
    d1 = (log(S0 / strike) + (RATE + .5 * SIGMA**2) * T) / total_vol
    d2 = d1 - total_vol
    return strike * exp(-RATE*T) * normal.cdf(-d2) - S0 * normal.cdf(-d1)

def insurance_strike():
    lo, hi = 1e-6 * S0, 10 * S0
    for _ in range(200):
        mid = .5 * (lo + hi)
        lo, hi = (mid, hi) if S0 + put_premium(mid) - CAPITAL / FLOOR * mid > 0 else (lo, mid)
    return .5 * (lo + hi)


def main():
    K = insurance_strike()
    shares = FLOOR / K
    plain_shares = CAPITAL / S0
    grid = np.unique(np.r_[np.linspace(.65*S0, 1.35*S0, 361), K, ST])
    plain = plain_shares * grid
    insured = shares * np.maximum(grid, K)
    assert np.all(insured >= FLOOR - 1e-8)
    write_csv("SFEoptman", ["terminal_stock_USD", "uninsured_USD", "insured_USD"], zip(grid, plain, insured))
    result = {"strike": K, "shares": shares, "puts": shares, "put": put_premium(K), "plain_shares": plain_shares,
              "uninsured_end": plain_shares * ST, "insured_end": shares * max(ST, K),
              "put_payoff_total": shares * max(K - ST, 0),
              # Below this price the uninsured portfolio is worth less than the floor.
              "crossover": FLOOR / plain_shares}
    write_csv("SFEoptman_summary", list(result), [list(result.values())])
    fig, ax = axes("Amazon share price at expiry (USD)", "Portfolio value (USD thousands)")
    ax.plot(grid, plain / 1000, color="#0057D9", label="Uninsured")
    ax.plot(grid, insured / 1000, "--", color="#E84A00", label="Insured with puts")
    ax.axhline(FLOOR / 1000, color="0.6", lw=.7)
    ax.axvline(K, color="0.7", ls=":", lw=.7)
    ax.scatter([ST, ST], [result["uninsured_end"] / 1000, result["insured_end"] / 1000],
               color="#BA007C", s=24, zorder=3, label="Observed close, 25 Nov")
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, "SFEoptman")
    return result


if __name__ == "__main__":
    print(main())
