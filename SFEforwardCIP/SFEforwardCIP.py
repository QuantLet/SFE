"""EUR/USD forward price from covered interest parity at observed zero yields.

Author: Daniel Traian Pele
"""
import datetime as dt
import math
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

START, END = "2026-08-27", "2026-11-25"
DAYS = (dt.date.fromisoformat(END) - dt.date.fromisoformat(START)).days
T = DAYS / 365
FX = history("EURUSD.FOREX")
SPOT, SPOT_END = FX[START], FX[END]
R_USD = history("SVENY01")[START] / 100       # domestic rate r
R_EUR = history("ECB.AAA.SR_1Y")[START] / 100  # foreign rate, acts as dividend yield d
NOTIONAL = 1_000_000
DELIVERY = 1.17                                 # Chapter 1 delivery rate


def forward(tau):
    return SPOT * np.exp((R_USD - R_EUR) * tau)


def value(strike, tau):
    """Value in USD per EUR of a long forward, Theorem 2.1 part 3 with b = r - d."""
    return SPOT * math.exp(-R_EUR * tau) - strike * math.exp(-R_USD * tau)


def main():
    fwd = float(forward(T))
    v = value(DELIVERY, T)
    assert abs(value(fwd, T)) < 1e-12
    write_csv("SFEforwardCIP",
              ["inception", "expiry", "spot_USD_per_EUR", "r_USD_cc", "r_EUR_cc", "tau_years",
               "forward_USD_per_EUR", "delivery_USD_per_EUR", "value_long_per_EUR_USD",
               "value_long_EUR1m_USD", "spot_expiry_USD_per_EUR"],
              [[START, END, SPOT, R_USD, R_EUR, T, fwd, DELIVERY, v, NOTIONAL * v, SPOT_END]])
    days = np.arange(0, 366)
    fig, ax = axes("Days to delivery from 27 Aug 2026", "USD per EUR")
    ax.plot(days, forward(days / 365), color="#0057D9", label="Forward price $S_t e^{(r-d)\\tau}$")
    ax.axhline(DELIVERY, color="#E84A00", ls="--", lw=1, label="Delivery rate 1.17")
    ax.scatter([DAYS], [SPOT_END], color="#BA007C", s=24, zorder=3, label="Observed close, 25 Nov")
    ax.axvline(DAYS, color="0.7", ls=":", lw=.7)
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, "SFEforwardCIP")
    return {"forward": fwd, "value_per_eur": v, "value_notional": NOTIONAL * v}


if __name__ == "__main__":
    print(main())
