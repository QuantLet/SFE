"""One-period binary model for the Amazon call: hedge portfolio and martingale measure.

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
K = 5 * round(S0 / 5)
GROWTH = math.exp(RATE * T)

def axes(xlabel, ylabel):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "pdf.fonttype": 42})
    fig, ax = plt.subplots(figsize=(5.5, 2.95), layout="constrained")
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.spines[["top", "right"]].set_visible(False)
    ax.axhline(0, color="0.6", linewidth=.7)
    return fig, ax

def save(fig, name):
    import matplotlib.pyplot as plt
    fig.savefig(OUTPUT / (name + ".pdf"), transparent=True, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUTPUT / (name + ".png"), dpi=180, transparent=True)
    plt.close(fig)

def black_scholes_call():
    normal = NormalDist()
    total_vol = SIGMA * sqrt(T)
    d1 = (log(S0 / K) + (RATE + .5 * SIGMA**2) * T) / total_vol
    return S0 * normal.cdf(d1) - K * exp(-RATE*T) * normal.cdf(d1 - total_vol)


def main():
    up, down = S0 * exp(SIGMA * sqrt(T)), S0 * exp(-SIGMA * sqrt(T))
    c_up, c_down = max(up - K, 0), max(down - K, 0)
    shares = (c_up - c_down) / (up - down)
    bond_face = (up * c_down - down * c_up) / (up - down)   # payoff of the bond position at T
    bond_now = bond_face / GROWTH
    hedge_price = shares * S0 + bond_now
    q = (GROWTH * S0 - down) / (up - down)
    martingale_price = (q * c_up + (1 - q) * c_down) / GROWTH
    assert abs(hedge_price - martingale_price) < 1e-10 and 0 < q < 1
    assert abs(q * up + (1 - q) * down - GROWTH * S0) < 1e-10
    result = {"S_up": up, "S_down": down, "C_up": c_up, "C_down": c_down, "shares": shares,
              "bond_face": bond_face, "bond_now": bond_now, "q": q, "price": hedge_price,
              "black_scholes": black_scholes_call(), "replica_at_close": shares * ST + bond_face,
              "call_at_close": max(ST - K, 0)}
    write_csv("SFEbinaryOnePeriod", list(result), [list(result.values())])
    grid = np.linspace(.75 * down, 1.1 * up, 301)
    fig, ax = axes("Amazon share price at expiry (USD)", "USD per share")
    ax.plot(grid, np.maximum(grid - K, 0), color="#0057D9", label="Call payoff")
    ax.plot(grid, shares * grid + bond_face, "--", color="#E84A00", label="Hedge portfolio")
    ax.scatter([down, up], [c_down, c_up], color="0.2", s=18, zorder=3, label="Model states")
    ax.scatter([ST], [result["replica_at_close"]], color="#BA007C", s=24, zorder=3, label="Observed close, 25 Nov")
    fig.legend(loc="outside lower center", ncols=4, frameon=False, fontsize=8)
    save(fig, "SFEbinaryOnePeriod")
    return result


if __name__ == "__main__":
    print(main())
