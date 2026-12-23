"""Statistics of Financial Markets, sixth edition, Chapter 14. Returns, 2026-12-23."""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import font_manager

BLUE, RED = "#0B4574", "#D9374C"
FONT = (
    "Helvetica Neue"
    if any(f.name == "Helvetica Neue" for f in font_manager.fontManager.ttflist)
    else "DejaVu Sans"
)
plt.rcParams.update(
    {
        "font.family": FONT,
        "font.size": 18,
        "mathtext.fontset": "stix",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "pdf.fonttype": 42,
    }
)
import sys
import csv
from urllib.request import urlopen
from io import StringIO

URL = "https://raw.githubusercontent.com/QuantLet/SFE/bb766616df6f794a197532813199bae79a61fa0c/QID-2196-SFEclose/2004-2014_dax_ftse.csv"


def sample(path=None):
    raw = Path(path).read_text() if path else urlopen(URL,timeout=40).read().decode()
    data = list(csv.DictReader(StringIO(raw)))
    dates = np.array([row["Date"] for row in data],dtype="datetime64[D]")
    names = ["FTSE 100","BAYER","SIEMENS","VOLKSWAGEN"]
    levels = np.array([[float(row[name]) for name in names] for row in data])
    assert len(data)==2609 and np.all(dates[1:]>dates[:-1]) and np.all(levels>0)
    assert str(dates[0])=="2004-05-07" and str(dates[-1])=="2014-05-07"
    returns = 100*np.diff(np.log(levels),axis=0)
    np.testing.assert_allclose(returns.sum(axis=0),100*np.log(levels[-1]/levels[0]))
    return dates[1:], returns


NAMES = ["FTSE 100","Bayer","Siemens","Volkswagen"]


def save(draw, values, stem):
    fig = plt.figure(figsize=(12.5, 5.25))
    draw(fig, values)
    for ext in (".pdf",".png"):
        fig.savefig(Path(__file__).with_name(stem+ext),transparent=True,dpi=180)
    plt.close(fig)


def table(fig, rows, columns, data, colours, size=19):
    ax = fig.add_axes([.012,.025,.97,.95])
    ax.set(xlim=(0,1),ylim=(-.6,len(rows)+.75))
    ax.axis("off")
    positions = np.linspace(.225,.99,len(columns),endpoint=False)+.3825/len(columns)
    for x,label in zip(positions,columns):
        ax.text(x,len(rows)+.24,label,ha="center",va="center",fontsize=size,color=BLUE)
    ax.axhline(len(rows)-.34,lw=1,color=BLUE)
    for j,(label,line) in enumerate(zip(rows,data)):
        y = len(rows)-1-j
        ax.text(.005,y,label,va="center",fontsize=size)
        for i,(x,value) in enumerate(zip(positions,line)):
            ax.text(x,y,value,ha="center",va="center",fontsize=size,color=colours(j,i))
def critical():
    """Giraitis et al. (2003), Remark 3.3. Tail of the centred bridge variance."""
    from math import pi

    j = np.arange(1, 51)
    low, high = 0.0, 1.0
    for _ in range(60):
        x = (low + high) / 2
        tail = 2 * np.sum((-1.0) ** (j - 1) * np.exp(-2 * pi * pi * j * j * x))
        if tail > 0.05:
            low = x
        else:
            high = x
    assert round(x, 3) == 0.187
    return x


def vs(z, q):
    """V/S statistic with Bartlett weights 1-j/(q+1) and divisor T."""
    x = z - z.mean()
    n = len(x)
    g = np.array([x[: n - j] @ x[j:] / n for j in range(q + 1)])
    lrv = g[0] + 2 * np.dot(1 - np.arange(1, q + 1) / (q + 1), g[1:])
    s = x.cumsum()
    assert lrv > 0 and abs(s[-1]) < 1e-8
    return s.var() / (n * lrv)




def statistics(fig, r):
    # Constant mean and scale. Squared standardized residuals, not fitted GARCH errors.
    u = r-r.mean(axis=0)
    z = u/u.std(axis=0)
    y = z**2-1
    n = len(y)
    rho = np.array([(y[k:]*y[:-k]).sum(0)/(y*y).sum(0) for k in range(1,25)])
    q = n*(rho**2).sum(axis=0)
    for j,s in enumerate(y.T):
        ac = np.correlate(s,s,"full")[n:n+24]/(s@s)
        np.testing.assert_allclose(q[j], n*(ac@ac))
    values = np.array([r.std(0,ddof=1),r.min(0),r.max(0),(z**3).mean(0),(z**4).mean(0)-3,q])
    print("Statistics",values)
    table(fig,["Std. dev. (%)","Minimum (%)","Maximum (%)","Skewness","Excess kurtosis",r"$Q^2(24)$"],
          NAMES,[[f"{x:.2f}" for x in row] for row in values],
          lambda j,i: RED if j==5 else "black",19)


def rescaled(fig, r):
    qs = [5,10,32,40,110]
    c = critical()
    values = np.array([[vs(s,q) for s in np.column_stack((abs(r),r*r)).T] for q in qs])
    print("V/S",values)
    names = ["FTSE","Bayer","Siemens","VW"]
    table(fig,[rf"$q={q}$" for q in qs],names*2,
          [[f"{x:.3f}" for x in row] for row in values],
          lambda j,i: RED if values[j,i]<=c else "black",16)
    ax = fig.axes[0]
    ax.set_ylim(-.6,6.65)
    ax.text(.416,6.14,r"Absolute returns   $|r_t|$",ha="center",va="center",fontsize=19)
    ax.text(.80,6.14,r"Squared returns   $r_t^2$",ha="center",va="center",fontsize=19)
    ax.text(.005,5.24,"Bandwidth",va="center",color=BLUE,fontsize=16)
    ax.axvline(.6075,ymax=.95,lw=.7,color=BLUE)


if __name__=="__main__":
    r = sample(sys.argv[1] if len(sys.argv)>1 else None)[1]
    for draw in (statistics,rescaled):
        save(draw,r,"SFEfdescStat_"+draw.__name__)
