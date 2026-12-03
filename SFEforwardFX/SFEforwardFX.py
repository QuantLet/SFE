"""USD settlement of a long and a short EUR forward at an illustrative delivery rate.

Author: Daniel Traian Pele
"""
from decimal import Decimal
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
    ax.axhline(0, color="0.6", linewidth=.7)
    return fig, ax

def save(fig, name):
    import matplotlib.pyplot as plt
    fig.savefig(OUTPUT / (name + ".pdf"), transparent=True, metadata={"CreationDate": None, "ModDate": None})
    fig.savefig(OUTPUT / (name + ".png"), dpi=180, transparent=True)
    plt.close(fig)

START, END = "2026-08-27", "2026-11-25"
FX = history("EURUSD.FOREX")
NOTIONAL = 1_000_000
STRIKE = Decimal(str(FX[START])).quantize(Decimal("0.01"))
def main():
    spot = Decimal(str(FX[END]))
    pnl = NOTIONAL * (spot - STRIKE)
    write_csv("SFEforwardFX", ["inception", "expiry", "EUR_notional", "spot_initial_USD_per_EUR",
                               "delivery_USD_per_EUR", "spot_final_USD_per_EUR", "long_USD", "short_USD"],
              [[START, END, NOTIONAL, FX[START], STRIKE, spot, pnl, -pnl]])
    invoice = NOTIONAL * spot
    locked_cost = invoice - pnl
    assert locked_cost == NOTIONAL * STRIKE
    offset = NOTIONAL * (Decimal("1.15") - spot)
    write_csv("SFEforwardFX_invoice",
              ["spot_invoice_USD", "long_forward_USD", "hedged_cost_USD", "offset_forward_USD",
               "combined_forward_payoff_USD", "invoice_cost_after_offset_USD"],
              [[invoice, pnl, locked_cost, offset, pnl + offset, invoice - pnl - offset]])
    grid = np.linspace(float(STRIKE) - .12, float(STRIKE) + .12, 241)
    values = NOTIONAL * (grid - float(STRIKE)) / 1000
    fig, ax = axes("EUR/USD at expiry (USD per EUR)", "Payoff (USD thousands)")
    ax.plot(grid, values, label="Long EUR", color="#0057D9")
    ax.plot(grid, -values, "--", label="Short EUR", color="#E84A00")
    ax.scatter(float(spot), float(pnl)/1000, s=26, color="#BA007C", zorder=3, label="Observed close, 25 Nov")
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, "SFEforwardFX")
    return pnl

if __name__ == "__main__":
    print(main())
