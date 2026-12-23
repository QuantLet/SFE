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
    return returns


def comparison(fig, returns):
    ax = fig.add_axes([.18,.24,.77,.71])
    q = np.quantile(abs(returns),.95,axis=0)
    print("95th percentiles",q)
    for i,x in enumerate(q):
        c = BLUE if not i else RED
        ax.plot([0,x],[i,i],color=c,lw=3.4)
        ax.plot(x,i,"o",color=c,ms=11)
        ax.text(x+.14,i,f"{x:.2f}%",color=c,fontsize=19,va="center")
    ax.set(yticks=range(4),yticklabels=["FTSE 100","Bayer","Siemens","Volkswagen"],
           xlim=(0,5.6),ylim=(3.5,-.5),xlabel="95th percentile of absolute daily log returns (%)")
    ax.tick_params(axis="y",length=0,pad=10)


if __name__ == "__main__":
    fig = plt.figure(figsize=(12.5,5.25))
    comparison(fig,sample(sys.argv[1] if len(sys.argv)>1 else None))
    for ext in (".pdf",".png"):
        fig.savefig(Path(__file__).with_suffix(ext),transparent=True,dpi=180)
