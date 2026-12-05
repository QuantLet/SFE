"""Put-call parity, price bounds and strike convexity for the Chapter 1 Amazon options.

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
LOW, HIGH = K - 20, K + 20
GROWTH = math.exp(RATE * T)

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

def premium(kind, strike):
    normal = NormalDist()
    total_vol = SIGMA * sqrt(T)
    d1 = (log(S0 / strike) + (RATE + .5 * SIGMA**2) * T) / total_vol
    d2 = d1 - total_vol
    if kind == "call":
        return S0 * normal.cdf(d1) - strike * exp(-RATE*T) * normal.cdf(d2)
    if kind == "put":
        return strike * exp(-RATE*T) * normal.cdf(-d2) - S0 * normal.cdf(-d1)
    raise ValueError(kind)


def main():
    call, put = premium("call", K), premium("put", K)
    disc_strike = K * exp(-RATE * T)
    parity = S0 - disc_strike                       # value of a long forward with delivery price K
    assert abs((call - put) - parity) < 1e-10
    c_low, c_high = premium("call", LOW), premium("call", HIGH)
    butterfly = .5 * c_low + .5 * c_high - call     # Theorem 2.4 with lambda = 1/2
    spread = c_low - call                           # Theorem 2.5
    bound = (K - LOW) * exp(-RATE * T)
    assert butterfly >= 0 and 0 <= spread <= bound
    strikes = np.arange(180, 336, 1.)
    calls = np.array([premium("call", k) for k in strikes])
    puts = np.array([premium("put", k) for k in strikes])
    call_floor = np.maximum(S0 - strikes * exp(-RATE * T), 0)
    put_floor = np.maximum(strikes * exp(-RATE * T) - S0, 0)
    assert np.all(calls >= call_floor - 1e-10) and np.all(puts >= put_floor - 1e-10)
    assert np.all(np.diff(calls, 2) >= -1e-10) and np.all(np.diff(puts, 2) >= -1e-10)
    write_csv("SFEPutCall", ["strike_USD", "call_USD", "put_USD", "call_lower_bound_USD",
                             "put_lower_bound_USD", "call_minus_put_minus_forward_USD"],
              zip(strikes, calls, puts, call_floor, put_floor, calls - puts - (S0 - strikes*exp(-RATE*T))))
    summary = {"call": call, "put": put, "forward_value": parity, "discounted_strike": disc_strike,
               "forward_price": S0 * GROWTH, "call_low": c_low, "call_high": c_high,
               "put_low": premium("put", LOW), "put_high": premium("put", HIGH),
               "butterfly_cost": butterfly, "call_spread": spread, "spread_bound": bound,
               "forward_payoff": ST - K, "call_payoff": max(ST - K, 0), "put_payoff": max(K - ST, 0)}
    write_csv("SFEPutCall_summary", list(summary), [list(summary.values())])
    fig, ax = axes("Strike (USD)", "Option price (USD per share)")
    ax.plot(strikes, calls, color="#0057D9", label="Call")
    ax.plot(strikes, puts, color="#E84A00", label="Put")
    ax.plot(strikes, call_floor, color="#0057D9", ls=":", lw=1, label="Call lower bound")
    ax.plot(strikes, put_floor, color="#E84A00", ls=":", lw=1, label="Put lower bound")
    for strike in (LOW, K, HIGH):
        ax.axvline(strike, color="0.7", ls=":", lw=.7)
    ax.scatter([LOW, K, HIGH], [c_low, call, c_high], color="#BA007C", s=20, zorder=3, label="Calls used in the text")
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, "SFEPutCall")
    return summary


if __name__ == "__main__":
    print(main())
