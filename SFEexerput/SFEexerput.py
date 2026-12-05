"""Strike and position size of a static put insurance, for Example 2.5 and for Amazon.

Solves e^{-d tau} S_0 + P_K(S_0) - (V/F) K = 0 (case i) and
S_0 + P_K(S_0 - D_0) - (V/F)(K + D_T) = 0 (case ii) by bisection.

Author: Daniel Traian Pele
"""
import datetime as dt
import math
import statistics
from math import exp, log, sqrt
from statistics import NormalDist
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
AMZN = history("AMZN.US")
pretrade = [AMZN[day] for day in sorted(AMZN) if day <= START][-61:]
if len(pretrade) != 61:
    raise ValueError("A full window of 60 daily log returns is required.")
AMAZON = {"S0": AMZN[START], "ST": AMZN[END], "r": history("SVENY01")[START] / 100,
          "sigma": statistics.stdev(math.log(b / a) for a, b in zip(pretrade, pretrade[1:])) * math.sqrt(252),
          "T": DAYS / 365, "d": 0., "V": 100_000., "F": 95_000.}
TEXTBOOK = {"S0": 100., "r": .10, "sigma": .30, "T": 2., "d": .02, "D0": 5., "V": 100_000., "F": 95_000.}


def black_scholes(kind, spot, strike, r, sigma, tau, d=0.):
    normal = NormalDist()
    total_vol = sigma * sqrt(tau)
    d1 = (log(spot / strike) + (r - d + .5 * sigma**2) * tau) / total_vol
    d2 = d1 - total_vol
    if kind == "call":
        return spot * exp(-d*tau) * normal.cdf(d1) - strike * exp(-r*tau) * normal.cdf(d2)
    return strike * exp(-r*tau) * normal.cdf(-d2) - spot * exp(-d*tau) * normal.cdf(-d1)


def bisect(f, lo, hi):
    # f is strictly decreasing in K because dP/dK <= e^{-r tau} < V/F.
    for _ in range(200):
        mid = .5 * (lo + hi)
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return .5 * (lo + hi)


def continuous_case(p):
    """Case i: continuous dividend yield d, reinvested in the stock."""
    S0, r, s, T, d, V, F = (p[k] for k in ("S0", "r", "sigma", "T", "d", "V", "F"))
    K = bisect(lambda k: exp(-d*T)*S0 + black_scholes("put", S0, k, r, s, T, d) - V/F*k, 1e-6*S0, 10*S0)
    n = F / K * exp(-d*T)
    put, call = black_scholes("put", S0, K, r, s, T, d), black_scholes("call", S0, K, r, s, T, d)
    bond = F * exp(-r*T)
    options = n * exp(d*T)
    # Strategy 1 and strategy 2 cost the same initial capital by put-call parity.
    assert abs(n*S0 + options*put - V) < 1e-6 and abs(bond + options*call - V) < 1e-6
    return {"strike": K, "shares": n, "options": options, "put": put, "call": call,
            "bond": bond, "call_budget": V - bond}


def discrete_case(p):
    """Case ii: dividends with present value D0, invested in bonds."""
    S0, r, s, T, D0, V, F = (p[k] for k in ("S0", "r", "sigma", "T", "D0", "V", "F"))
    DT = D0 * exp(r*T)
    K = bisect(lambda k: S0 + black_scholes("put", S0 - D0, k, r, s, T) - V/F*(k + DT), 1e-6*S0, 10*S0)
    n = F / (K + DT)
    put, call = black_scholes("put", S0 - D0, K, r, s, T), black_scholes("call", S0 - D0, K, r, s, T)
    assert abs(n*S0 + n*put - V) < 1e-6
    return {"strike": K, "shares": n, "options": n, "put": put, "call": call, "DT": DT,
            "bond": F * exp(-r*T), "call_budget": n * call}


def table(p, sol, prices, dividends=0.):
    """Terminal value and holding-period return of the uninsured and the insured portfolio."""
    rows = []
    for ST in prices:
        if dividends:
            plain = p["V"] / p["S0"] * (ST + dividends)
            insured = sol["shares"] * (max(ST, sol["strike"]) + dividends)
        else:
            plain = p["V"] / p["S0"] * exp(p["d"]*p["T"]) * ST
            insured = sol["options"] * max(ST, sol["strike"])
        rows.append([ST, plain, 100*(plain/p["V"]-1), insured, 100*(insured/p["V"]-1), 100*insured/plain])
    return rows


HEADER = ["stock_price_T", "uninsured_value", "uninsured_return_pct", "insured_value",
          "insured_return_pct", "insured_pct_of_uninsured"]


def main():
    case_i, case_ii = continuous_case(TEXTBOOK), discrete_case(TEXTBOOK)
    amazon = continuous_case(AMAZON)
    grid = [70, 80, 90, 100, 110, 120, 130, 140]
    write_csv("SFEexerput_case_i", HEADER, table(TEXTBOOK, case_i, grid))
    write_csv("SFEexerput_case_ii", HEADER,
              table(TEXTBOOK, case_ii, sorted(grid + [round(case_ii["strike"], 2)]), case_ii["DT"]))
    write_csv("SFEexerput_amazon", HEADER,
              table(AMAZON, amazon, [200, 220, 240, AMAZON["ST"], 260, round(amazon["strike"], 2), 280, 300, 320]))
    keys = ["strike", "shares", "options", "put", "call", "bond", "call_budget"]
    write_csv("SFEexerput", ["case"] + keys,
              [[label] + [sol[k] for k in keys] for label, sol in
               (("textbook_i", case_i), ("textbook_ii", case_ii), ("amazon", amazon))])
    return {"case_i": case_i, "case_ii": case_ii, "amazon": amazon}


if __name__ == "__main__":
    print(main())
