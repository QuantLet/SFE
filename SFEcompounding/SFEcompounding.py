"""Reconcile annual, periodic and continuous compounding at the observed zero yield.

Author: Daniel Traian Pele
"""
import math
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

RATE = history("SVENY01")["2026-08-27"] / 100

def main():
    principal = 1000
    terminal = principal * math.exp(RATE)
    rows = []
    for k in (1, 2, 4, 12, 365):
        nominal = k * math.expm1(RATE / k)
        amount = principal * (1 + nominal / k)**k
        if not math.isclose(amount, terminal, rel_tol=1e-12):
            raise ArithmeticError("Inconsistent compounding conversion")
        rows.append([k, nominal, amount, principal * (1 + RATE/k)**k])
    rows.append(["continuous", RATE, terminal, terminal])
    write_csv("SFEcompounding", ["periods_per_year", "equivalent_nominal_rate",
              "equivalent_terminal_USD", "terminal_if_same_numeric_rate_USD"], rows)
    fig, ax = axes("Compounding frequency", "Terminal value (USD)")
    labels = ["Annual", "Semiannual", "Quarterly", "Monthly", "Daily", "Continuous"]
    ax.plot(labels, [r[2] for r in rows], "--", color="#0057D9", label="Equivalent rates")
    ax.plot(labels, [r[3] for r in rows], "o-", color="#E84A00", label="Same numerical rate")
    ax.tick_params(axis="x", labelsize=8)
    ax.ticklabel_format(axis="y", style="plain", useOffset=False)
    fig.legend(loc="outside lower center", ncols=3, frameon=False, fontsize=8)
    save(fig, "SFEcompounding")
    return terminal

if __name__ == "__main__":
    print(main())
